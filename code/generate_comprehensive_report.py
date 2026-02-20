#!/usr/bin/env python3
"""Generate comprehensive country-by-country analysis report"""

import pandas as pd
import numpy as np
import os

# Load all data
print('Loading data files...')
df_clusters = pd.read_csv('country_clusters_overall.csv')
df_alignment = pd.read_csv('country_alignment_scores.csv')
df_influence = pd.read_csv('influence_actors.csv')

presidencies = ['Reagan', 'Bush_Sr', 'Clinton', 'Bush_Jr', 'Obama', 'Trump_I', 'Biden', 'Trump_II']
pres_data = {}
for pres in presidencies:
    fname = f'presidency_clusters_{pres}.csv'
    if os.path.exists(fname):
        pres_data[pres] = pd.read_csv(fname)

df_ipi_pres = pd.read_csv('influence_power_index_presidency.csv')

leader_data = {}
for leader in ['USA', 'CHN', 'RUS']:
    fname = f'leader_followers_{leader}.csv'
    if os.path.exists(fname):
        leader_data[leader] = pd.read_csv(fname)

all_countries = sorted(df_clusters['country'].unique())

print(f'Found {len(all_countries)} countries')
print(f'Loaded data for {len(pres_data)} presidencies')
print('Creating comprehensive report...')

# Create detailed report
with open('COMPREHENSIVE_COUNTRY_ANALYSIS.md', 'w') as f:
    f.write('# Comprehensive Country-by-Country UN Voting Analysis\n')
    f.write('**Complete Dataset: 1946-2025 | 947,434 votes | 5,694 resolutions**\n\n')
    f.write('---\n\n')
    
    f.write('## OVERALL STATISTICS\n\n')
    f.write(f'- **Total Countries Analyzed:** {len(all_countries)}\n')
    f.write(f'- **Time Period:** 1946-2025 (79 years)\n')
    f.write(f'- **Total Resolutions:** 5,694\n')
    f.write(f'- **Total Votes:** 947,434\n')
    f.write(f'- **US Presidencies Analyzed:** {len(pres_data)}\n\n')
    
    f.write('---\n\n')
    f.write('## COUNTRY PROFILES\n\n')
    f.write('*Alphabetically ordered. Each profile includes cluster assignments, alignment scores, influence metrics, and temporal evolution.*\n\n')
    f.write('---\n\n')
    
    # Process each country
    for i, country in enumerate(all_countries, 1):
        if i % 20 == 0:
            print(f'Processing {i}/{len(all_countries)}...')
        
        f.write(f'### {i}. {country}\n\n')
        
        # Overall cluster
        cluster = df_clusters[df_clusters['country'] == country]['cluster'].values
        if len(cluster) > 0:
            f.write(f'**Overall Cluster:** {cluster[0]}\n\n')
        
        # Alignment scores
        align = df_alignment[df_alignment['country'] == country]
        if len(align) > 0:
            pro_us = align['pro_us'].values[0]
            f.write(f'**Overall Alignment:**\n')
            f.write(f'- Pro-US Score: {pro_us:.4f}\n')
            
            alignment_label = 'Strongly Pro-US' if pro_us > 0.4 else 'Pro-US' if pro_us > 0.2 else 'Leaning Pro-US' if pro_us > 0.05 else 'Neutral/Ambiguous' if abs(pro_us) <= 0.05 else 'Leaning Anti-US' if pro_us > -0.2 else 'Anti-US' if pro_us > -0.4 else 'Strongly Anti-US'
            f.write(f'- Classification: {alignment_label}\n\n')
        
        # Influence metrics
        infl = df_influence[df_influence['country'] == country]
        if len(infl) > 0:
            f.write(f'**Influence Metrics (Overall):**\n')
            f.write(f'- Eigenvector Centrality: {infl["centrality"].values[0]:.4f}\n')
            f.write(f'- Predictiveness: {infl["predictiveness"].values[0]:.4f}\n')
            f.write(f'- Betweenness: {infl["betweenness"].values[0]:.6f}\n\n')
        
        # IPI scores by presidency
        ipi_country = df_ipi_pres[df_ipi_pres['country'] == country]
        if len(ipi_country) > 0:
            f.write(f'**Influence Power Index by Presidency:**\n\n')
            f.write('| Presidency | IPI | Centrality | Predictiveness | Bloc Lead |\n')
            f.write('|-----------|-----|------------|----------------|-----------|\n')
            for _, row in ipi_country.iterrows():
                pres = row['presidency']
                ipi = row['IPI']
                cent = row['eigenvector_centrality']
                pred = row['predictiveness']
                bloc = row['bloc_leadership']
                f.write(f'| {pres} | {ipi:.3f} | {cent:.3f} | {pred:.3f} | {bloc:.3f} |\n')
            f.write('\n')
        
        # Presidency-level alignments
        f.write(f'**Alignment & Clustering by Presidency:**\n\n')
        f.write('| Presidency | Cluster | Pro-US | Pro-China | Pro-Russia |\n')
        f.write('|-----------|---------|--------|-----------|------------|\n')
        
        for pres in presidencies:
            if pres in pres_data:
                pres_df = pres_data[pres]
                country_data = pres_df[pres_df['country'] == country]
                if len(country_data) > 0:
                    cluster = country_data['cluster'].values[0]
                    pro_us = country_data['pro_us'].values[0]
                    pro_china = country_data['pro_china'].values[0]
                    pro_russia = country_data['pro_russia'].values[0]
                    f.write(f'| {pres} | {cluster} | {pro_us:.3f} | {pro_china:.3f} | {pro_russia:.3f} |\n')
        f.write('\n')
        
        # Leadership relationships
        relationships = []
        for leader, df_leader in leader_data.items():
            if country in df_leader['follower'].values:
                follower_data = df_leader[df_leader['follower'] == country]
                if len(follower_data) > 0:
                    score = follower_data['influence_score'].values[0]
                    agreement = follower_data['agreement'].values[0]
                    relationships.append((leader, score, agreement))
        
        if relationships:
            f.write(f'**Leadership Alignment:**\n')
            for leader, score, agreement in relationships:
                f.write(f'- {leader}: Influence Score {score:.3f}, Agreement {agreement:.1%}\n')
            f.write('\n')
        
        f.write('---\n\n')

print('Report complete: COMPREHENSIVE_COUNTRY_ANALYSIS.md')
print(f'Total: {len(all_countries)} country profiles')
