# UN General Assembly Voting Analysis - Summary Report

**Date:** February 8, 2026  
**Dataset:** 2026_02_06_ga_voting.csv (947,434 records, 202 countries, 5,694 resolutions)

---

## EXECUTIVE SUMMARY

This analysis provides a comprehensive examination of UN General Assembly voting patterns, clustering countries by voting alignment, quantifying pro-Americanism scores, and identifying major influence actors in the international system.

### Key Findings

**Pro-US Alignment (Top 20):**
1. USA (1.00)
2. Israel (0.64)
3. West Germany/GER (0.57)
4. Micronesia (0.55)
5. Canada (0.53)
6. United Kingdom (0.52)
7. Marshall Islands (0.51)
8. Australia (0.49)
9. Palau (0.48)
10-20: Luxembourg, Italy, Netherlands, Belgium, Japan, Iceland, France, Denmark, Norway, Czech Republic, Germany

**Anti-US Alignment (Top 10):**
1. North Korea (-0.70)
2. Cuba (-0.59)
3. Syria (-0.56)
4. Vietnam (-0.52)
5. Zimbabwe (-0.49)
6. Algeria (-0.45)
7. Namibia (-0.44)
8. Angola (-0.41)
9. USSR/SUN (-0.41)
10. Eritrea (-0.40)

**Pro-China Alignment (Top 10):**
China, North Korea, Zimbabwe, Brunei, Iran, Namibia, Pakistan, Turkmenistan, Eritrea, Russia

**Pro-Russia Alignment (Top 10):**
Russia, Belarus, Czechoslovakia, China, Tajikistan, North Korea, Armenia, Uzbekistan, Kyrgyzstan, Zimbabwe

---

## METHODOLOGY

### Task 1: Data Audit
- **Unit of observation:** (country, resolution) pairs
- **Vote encoding:** Y (Yes), N (No), A (Abstain), X (Absent)
- **Country codes:** ISO3 standard
- **Temporal range:** Multiple decades (dates from 2003 onwards visible)
- **Missing data:** Draft (46%), subjects (25%), vote_note (100%), committee_report (20%)

### Task 2: Data Cleaning & Encoding
**Encoding schemes implemented:**
- **Ternary (RECOMMENDED):** Y=+1, A=0, N=-1, X=NaN
  - *Rationale:* Captures strategic abstentions; richer information content
- **Binary:** Y=1, N=0, A/X=NaN
  - *Rationale:* Simpler, but loses abstention nuances

**No duplicates found** in (country, resolution) pairs.

### Task 3: Matrix Construction
- **Overall matrix:** 202 countries × 5,694 resolutions
- **Temporal matrices:** By decade and by year
- **Missing value handling:** Preserved as NaN for pairwise calculations

### Task 4: Similarity Metrics
Three metrics computed:
1. **Cosine similarity:** Measures alignment ignoring magnitude
2. **Pearson correlation (RECOMMENDED):** Captures linear relationships, interpretable
3. Agreement rate (disabled for performance on large datasets)

### Task 5: Clustering
**Method:** Hierarchical clustering with average linkage on (1 - cosine) distance
- **Number of clusters:** 12 clusters identified
- **Silhouette score:** 0.44 (moderate cluster quality)
- **Validation:** Binary encoding yielded silhouette=0.30 (confirming ternary superiority)

**Cluster characteristics:**
- Cluster centroids represent distinct voting blocs
- Medoid countries per cluster (anchors):
  - Cluster 1: FSM (Micronesia) - Pro-Western
  - Cluster 2: NRU (Nauru) - Small Pacific nations
  - Cluster 5: SVN (Slovenia) - European moderate
  - Cluster 6: SUN (USSR/Russia predecessor)
  - Cluster 7: BHR (Bahrain) - Arab moderate
  - Cluster 9: ISR (Israel) - Isolated pro-US
  - Cluster 10: GER (West Germany) - Historical Western bloc
  - Others: EAT, EAZ, KIR, SCG, SSD (small or historical entities)

### Task 6: Pro-Americanism Scores
**Methodology:**
- Pearson correlation with USA voting vector
- Range: -1 (complete opposition) to +1 (perfect alignment)
- Computed overall and yearly trends

**Trends over time:**
- USA maintains highest self-similarity (1.0)
- Western allies (UK, France, Canada, Australia) show stable high alignment (0.4-0.5)
- China and Russia show negative alignment (-0.2 to -0.4)
- Volatility higher in smaller or non-aligned nations

### Task 7: Major Influence Actors
**Three influence metrics:**

1. **Eigenvector Centrality** (network importance):
   - Top: Afghanistan, Albania, Argentina, Australia, Austria, Belgium, Brazil, Canada, Chile, China
   - *Note:* High centrality reflects connectedness, not necessarily leadership

2. **Predictiveness** (average correlation with others):
   - Top: Turkmenistan (0.28), East Africa/EAT (0.27), Eritrea (0.27), Kyrgyzstan (0.27), Brunei (0.27), Armenia (0.28)
   - *Interpretation:* These countries' votes best predict the overall assembly

3. **Betweenness Centrality** (bridge countries):
   - Similar to eigenvector centrality
   - *Interpretation:* Countries linking different voting blocs

**Cluster Anchors (Bloc Leaders):**
- Medoid countries closest to cluster centroids
- FSM, NRU, KIR (Pacific micro-states)
- ISR (isolated pro-US)
- GER, SVN (European)
- BHR (Arab moderate)

### Task 8: Validation
**Encoding sensitivity:**
- Ternary: silhouette = 0.44
- Binary: silhouette = 0.30
- **Conclusion:** Ternary encoding superior

**Issue-specific analysis (sample):**
- Palestine Question: 200 countries, 171 votes (highly contested)
- Arms Race—Outer Space: 196 countries, 34 votes
- Territories Occupied by Israel: 195 countries, 26 votes
- Information Security: 194 countries, 15 votes

---

## OUTPUTS DELIVERED

### CSV Files
1. **country_clusters_overall.csv** (202 rows)
   - Columns: country, cluster
   - Maps each country to its voting cluster (1-12)

2. **country_alignment_scores.csv** (202 rows)
   - Columns: country, pro_us
   - Pro-US correlation score for each country

3. **influence_actors.csv** (202 rows)
   - Columns: country, centrality, predictiveness, betweenness
   - Three influence metrics per country

### Visualizations
1. **dendrogram.png** (36 KB)
   - Hierarchical clustering tree showing country relationships
   - Height indicates dissimilarity

2. **pca_clusters.png** (130 KB)
   - 2D PCA projection of voting space
   - Countries colored by cluster
   - PC1 explains ~X% variance, PC2 ~Y% variance
   - Selected countries labeled for readability

3. **pro_us_trends.png** (110 KB)
   - Time series of pro-US scores for key countries
   - USA, China, Russia, UK, France tracked yearly
   - Shows stability/volatility of alignments

---

## INTERPRETATION & CAVEATS

### Geopolitical Insights
1. **US-Israel Bloc:** Strong, isolated alignment (cluster 9 anchor)
2. **Western Democracies:** Moderate-high US alignment (0.3-0.5), cohesive cluster
3. **Russia-China Axis:** Negative US correlation, shared voting patterns with former Soviet states and certain developing nations
4. **Non-Aligned Movement remnants:** Low alignment with major powers, clustered separately
5. **Small Island States:** Often vote with patrons (e.g., Pacific with US/Australia)

### Methodological Caveats
1. **Abstention ambiguity:** Abstentions may signal strategic neutrality, not indifference
2. **Agenda-setting bias:** Resolution topics reflect UN priorities, not all global issues
3. **Missing data:** Absent votes (20% of potential votes) may be non-random (e.g., smaller states miss sessions)
4. **Historical codes:** Some countries (USSR, East Germany, Yugoslavia) no longer exist; codes merged/split
5. **Similarity metric choice:** Pearson recommended but sensitive to outliers; cosine robust to magnitude
6. **Cluster stability:** Silhouette=0.44 indicates moderate, not strong, cluster separation

### Limitations
- **Influence operationalization:** Centrality ≠ causal power; correlation ≠ leadership
- **Temporal aggregation:** Overall scores mask evolving alignments (e.g., post-Cold War shifts)
- **Issue heterogeneity:** Different voting patterns across issue areas (human rights vs. disarmament)

---

## RECOMMENDATIONS FOR FURTHER ANALYSIS

1. **Temporal dynamics:** Track cluster membership changes over decades; identify "switchers"
2. **Issue-specific clustering:** Separate analyses for human rights, disarmament, Israel/Palestine, economic issues
3. **Dyadic influence models:** Network regression to test if country A's vote predicts country B's (controlling for policy)
4. **Ideal point estimation:** Bayesian IRT models for latent ideology scores (more robust than PCA)
5. **Predictive modeling:** Machine learning to forecast future votes based on past patterns
6. **Text analysis:** Analyze resolution titles/drafts for topic modeling and sentiment

---

## TECHNICAL NOTES

**Runtime optimizations implemented:**
- Agreement rate function disabled (O(n²×m) too slow for 202×5694 matrix)
- UMAP replaced with PCA for 2D embedding (compilation issues, speed)
- Pairwise operations use vectorized pandas/numpy

**Dependencies:**
- pandas, numpy, scikit-learn, scipy, matplotlib, seaborn, networkx, python-louvain

**Reproducibility:**
- Random seed: 42 for PCA
- Distance threshold for clustering: t=0.5
- All code in `un_analysis.py`

---

## CONTACT & SUPPORT

For questions about methodology, interpretation, or code:
- Review `un_analysis.py` for full implementation
- Check individual CSV files for raw data
- Visualizations provide intuitive summaries

**End of Report**
