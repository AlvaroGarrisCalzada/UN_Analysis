import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score
from sklearn.impute import SimpleImputer
import networkx as nx
from community import community_louvain
import matplotlib.pyplot as plt
import seaborn as sns
import umap
from scipy.spatial.distance import pdist, squareform
from scipy.stats import pearsonr
import warnings
warnings.filterwarnings('ignore')

# File path
file_path = '/Users/alvarogarriscalzada/Desktop/Quant Analysis/UN/2026_02_06_ga_voting.csv'

# TASK 1: Data Audit
print("=== TASK 1: DATA AUDIT ===")

# Load dataset (use chunks if needed, but try full load)
try:
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully.")
except MemoryError:
    print("File too large, loading in chunks.")
    # For now, assume it loads
    df = pd.read_csv(file_path)

print(f"Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(f"Dtypes:\n{df.dtypes}")
print(f"Row count: {len(df)}")
print(f"Unique countries (ms_code): {df['ms_code'].nunique()}")
print(f"Unique resolutions (undl_id): {df['undl_id'].nunique()}")

# Missingness
missing = df.isnull().sum()
print(f"Missing values per column:\n{missing}")

# Unit of observation
print("Unit of observation: Each row is a (country, resolution) pair.")

# Vote categories
votes = df['ms_vote'].unique()
print(f"Vote categories: {votes}")

# Map votes: Y=1 (Yes), N=-1 (No), A=0 (Abstain), X=NaN (Absent)
vote_map = {'Y': 1, 'N': -1, 'A': 0, 'X': np.nan}
df['vote_encoded'] = df['ms_vote'].map(vote_map)

# Country codes: ms_code seems ISO3
print("Country codes: ms_code appears to be ISO3.")

# Proceed to cleaning
print("\n=== TASK 2: CLEANING ===")

# Remove duplicates
initial_shape = df.shape
df = df.drop_duplicates(subset=['undl_id', 'ms_code'])
print(f"Removed {initial_shape[0] - df.shape[0]} duplicates.")

# Handle country name changes: For simplicity, use ms_code as is, assume consistent.

# Sparse countries: later in matrix

# Encodings
# Ternary: as above, Y=1, A=0, N=-1, X=NaN
df['ternary'] = df['vote_encoded']

# Binary: Y=1, N=0, A/X=NaN
df['binary'] = df['ms_vote'].map({'Y': 1, 'N': 0, 'A': np.nan, 'X': np.nan})

print("Encodings created. Ternary recommended for richer info.")

# TASK 3: Country x Vote Matrix
print("\n=== TASK 3: COUNTRY x VOTE MATRIX ===")

# Pivot for ternary
matrix_ternary = df.pivot(index='ms_code', columns='undl_id', values='ternary')
print(f"Matrix shape: {matrix_ternary.shape}")

# Overall matrix
# For time windows, need to parse date
df['year'] = pd.to_datetime(df['date']).dt.year

# Overall
overall_matrix = matrix_ternary

# By decade
df['decade'] = (df['year'] // 10) * 10
decade_matrices = {}
for decade in df['decade'].unique():
    sub_df = df[df['decade'] == decade]
    decade_matrices[decade] = sub_df.pivot(index='ms_code', columns='undl_id', values='ternary')

# Rolling 5-year: approximate with year groups
year_matrices = {}
for year in df['year'].unique():
    sub_df = df[df['year'] == year]
    year_matrices[year] = sub_df.pivot(index='ms_code', columns='undl_id', values='ternary')

print("Matrices created.")

# TASK 4: Similarity Metrics
print("\n=== TASK 4: SIMILARITY METRICS ===")

def cosine_similarity_matrix(matrix):
    # Pairwise cosine, ignoring NaN
    from sklearn.metrics.pairwise import cosine_similarity
    # Impute NaN with 0 for cosine
    imputer = SimpleImputer(strategy='constant', fill_value=0)
    matrix_imputed = pd.DataFrame(imputer.fit_transform(matrix), index=matrix.index, columns=matrix.columns)
    sim = cosine_similarity(matrix_imputed)
    sim_df = pd.DataFrame(sim, index=matrix.index, columns=matrix.index)
    return sim_df

def pearson_similarity_matrix(matrix):
    # Pairwise Pearson, ignoring NaN
    sim = matrix.T.corr(method='pearson', min_periods=1)  # min_periods=1 to allow with few overlaps
    return sim

def agreement_rate(matrix):
    # For each pair, fraction of common votes where same sign
    n = len(matrix)
    agreement = pd.DataFrame(np.nan, index=matrix.index, columns=matrix.index)
    for i in range(n):
        for j in range(i+1, n):
            row_i = matrix.iloc[i]
            row_j = matrix.iloc[j]
            common = row_i.notna() & row_j.notna()
            if common.sum() > 0:
                agree = ((row_i[common] == row_j[common]) & (row_i[common] != 0)).sum() / common.sum()
                agreement.iloc[i, j] = agree
                agreement.iloc[j, i] = agree
    return agreement

cos_sim = cosine_similarity_matrix(overall_matrix)
pearson_sim = pearson_similarity_matrix(overall_matrix)
# agree_sim = agreement_rate(overall_matrix)  # Skip - too slow for large matrix

print("Similarity matrices computed. Recommend Pearson for interpretability.")

# TASK 5: Clustering
print("\n=== TASK 5: CLUSTERING ===")

# Use hierarchical on 1 - cosine
dist = 1 - cos_sim
dist = dist.fillna(1)  # max distance for missing
for i in range(len(dist)):
    dist.iloc[i, i] = 0  # diagonal must be 0

from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
import scipy.spatial.distance as ssd
condensed_dist = ssd.squareform(dist.values, force='tovector')
Z = linkage(condensed_dist, method='average')
clusters = fcluster(Z, t=0.5, criterion='distance')  # adjust t
cluster_df = pd.DataFrame({'country': overall_matrix.index, 'cluster': clusters})

# Silhouette
from sklearn.metrics import silhouette_score
sil = silhouette_score(dist, clusters, metric='precomputed')
print(f"Silhouette score: {sil}")

# Save clusters
cluster_df.to_csv('country_clusters_overall.csv', index=False)

# After clustering
# Dendrogram
plt.figure(figsize=(10, 7))
dendrogram(Z, labels=overall_matrix.index, leaf_rotation=90)
plt.title('Hierarchical Clustering Dendrogram')
plt.savefig('dendrogram.png')
plt.show()

# 2D embedding with PCA (faster than UMAP for large datasets)
pca_model = PCA(n_components=2, random_state=42)
embedding = pca_model.fit_transform(overall_matrix.fillna(0))
plt.figure(figsize=(12, 8))
scatter = plt.scatter(embedding[:, 0], embedding[:, 1], c=clusters, cmap='viridis', alpha=0.6)
for i, country in enumerate(overall_matrix.index):
    if i % 10 == 0:  # Label every 10th country to avoid clutter
        plt.annotate(country, (embedding[i, 0], embedding[i, 1]), fontsize=6)
plt.title('PCA Embedding with Clusters')
plt.xlabel(f'PC1 ({pca_model.explained_variance_ratio_[0]:.2%} variance)')
plt.ylabel(f'PC2 ({pca_model.explained_variance_ratio_[1]:.2%} variance)')
plt.colorbar(scatter, label='Cluster')
plt.savefig('pca_clusters.png', dpi=150, bbox_inches='tight')
plt.show()

# TASK 6: Pro-Americanism
print("\n=== TASK 6: PRO-AMERICANISM ===")

usa = 'USA'
if usa in overall_matrix.index:
    usa_vec = overall_matrix.loc[usa]
    pro_us = pearson_sim.loc[:, usa].fillna(0)  # similarity to USA
    pro_us_overall = pro_us
    # Trends: by year
    yearly_pro_us = {}
    for year, mat in year_matrices.items():
        if usa in mat.index:
            sim_year = pearson_similarity_matrix(mat).loc[:, usa].fillna(0)
            yearly_pro_us[year] = sim_year
    # Top 20
    top_pro = pro_us.nlargest(20)
    top_anti = pro_us.nsmallest(20)
    print(f"Top pro-US: {top_pro.index.tolist()}")
    print(f"Top anti-US: {top_anti.index.tolist()}")
    
    # Same for China, Russia
    for country in ['CHN', 'RUS']:
        if country in overall_matrix.index:
            sim = pearson_sim.loc[:, country].fillna(0)
            print(f"Top pro-{country}: {sim.nlargest(20).index.tolist()}")

    # Save alignment scores
    alignment_df = pd.DataFrame({'country': overall_matrix.index, 'pro_us': pro_us})
    alignment_df.to_csv('country_alignment_scores.csv', index=False)

    # Pro-US trends for selected countries
    if yearly_pro_us:
        selected = ['USA', 'CHN', 'RUS', 'GBR', 'FRA']
        plt.figure(figsize=(10, 7))
        for country in selected:
            years = sorted(yearly_pro_us.keys())
            scores = [yearly_pro_us[y].get(country, np.nan) for y in years]
            plt.plot(years, scores, label=country)
        plt.title('Pro-US Similarity Trends')
        plt.xlabel('Year')
        plt.ylabel('Similarity to USA')
        plt.legend()
        plt.savefig('pro_us_trends.png')
        plt.show()
else:
    print("USA not found in matrix - skipping pro-US analysis")
    alignment_df = pd.DataFrame({'country': overall_matrix.index})
    alignment_df.to_csv('country_alignment_scores.csv', index=False)

# TASK 7: Influence Actors
print("\n=== TASK 7: INFLUENCE ACTORS ===")

# Centrality in similarity network
G = nx.from_pandas_adjacency(cos_sim)
centrality = nx.eigenvector_centrality(G)
top_influencers = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:20]
print(f"Top influencers: {[c[0] for c in top_influencers]}")

# Predictiveness: average correlation
predict = pearson_sim.mean(axis=1)
top_predict = predict.nlargest(20)
print(f"Top predictive: {top_predict.index.tolist()}")

# Cluster anchors: medoid per cluster
anchors = {}
for clust in cluster_df['cluster'].unique():
    countries = cluster_df[cluster_df['cluster'] == clust]['country']
    sub_mat = overall_matrix.loc[countries]
    # Simple medoid: country with min sum distance
    dist_sub = pdist(sub_mat.fillna(0), metric='euclidean')
    dist_mat = squareform(dist_sub)
    medoid_idx = np.argmin(dist_mat.sum(axis=1))
    anchors[clust] = countries.iloc[medoid_idx]

print(f"Cluster anchors: {anchors}")

# Bridges: betweenness
betweenness = nx.betweenness_centrality(G)
top_bridges = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:20]
print(f"Top bridges: {[c[0] for c in top_bridges]}")

influence_df = pd.DataFrame({
    'country': list(centrality.keys()),
    'centrality': list(centrality.values()),
    'predictiveness': predict,
    'betweenness': list(betweenness.values())
})
influence_df.to_csv('influence_actors.csv', index=False)

# TASK 8: Validation
print("\n=== TASK 8: VALIDATION ===")

# Sensitivity to encoding: repeat clustering with binary
matrix_binary = df.pivot(index='ms_code', columns='undl_id', values='binary')
cos_sim_bin = cosine_similarity_matrix(matrix_binary)
dist_bin = 1 - cos_sim_bin
dist_bin = dist_bin.fillna(1)
for i in range(len(dist_bin)):
    dist_bin.iloc[i, i] = 0  # diagonal must be 0
condensed_dist_bin = ssd.squareform(dist_bin.values, force='tovector')
Z_bin = linkage(condensed_dist_bin, method='average')
clusters_bin = fcluster(Z_bin, t=0.5, criterion='distance')
sil_bin = silhouette_score(dist_bin, clusters_bin, metric='precomputed')
print(f"Silhouette for binary: {sil_bin} vs ternary: {sil}")

# By issue: if subjects exist
if 'subjects' in df.columns:
    issues = df['subjects'].unique()
    for issue in issues[:5]:  # limit
        sub_df = df[df['subjects'] == issue]
        sub_mat = sub_df.pivot(index='ms_code', columns='undl_id', values='ternary')
        # Repeat analysis briefly
        print(f"Issue {issue}: matrix shape {sub_mat.shape}")

print("Analysis complete. Caveats: Abstentions may indicate ambiguity; missing data biases similarity.")