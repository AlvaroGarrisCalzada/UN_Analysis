# Quantitative Analysis of United Nations General Assembly Voting Patterns (1981-2025)

## Global Alignment, Bloc Formation, and the Structural Isolation of the United States

**Author:** Alvaro Garriscalzada  
**Date:** February 2026  
**Dataset:** United Nations Digital Library -- 947,434 vote records, 5,694 resolutions, 202 member states  

---

### Abstract

This repository contains the data, code, and analytical outputs of a quantitative study examining voting patterns in the United Nations General Assembly (UNGA) across eight United States presidential administrations, from Reagan (1981) through Trump II (2025). The study applies Pearson correlation-based alignment scoring, K-means clustering on PCA-reduced vote matrices, and topic-level disaggregation to 947,434 individual vote records sourced from the UN Digital Library. The principal finding is the structural and persistent isolation of the United States within the General Assembly across all administrations and all substantive topic categories. The United States achieves majority agreement with the Assembly on only one of ten topic categories (Terrorism and Security, at 51.6%), while China maintains the highest global agreement rate on every single topic. The Biden-to-Trump II presidential transition triggered the largest cluster realignment observed in the dataset, with 97.4% of member states changing voting cluster. These findings indicate that U.S. isolation in the UNGA is an architectural feature of the institution's one-country-one-vote system and the predominance of Global South priorities on its agenda, rather than a consequence of any individual administration's foreign policy.

---

### Repository Structure

```
unga-global-alignment-analysis/
|-- paper/
|   |-- UNGA_VOTING_ANALYSIS_PAPER.md        # Full academic paper
|-- code/
|   |-- un_analysis.py                        # Core analysis pipeline
|   |-- un_presidency_influence.py            # Presidency-segmented analysis
|   |-- generate_comprehensive_report.py      # Report generation
|-- data/
|   |-- raw/
|   |   |-- 2026_02_06_ga_voting.csv          # Raw voting records (947,434 rows)
|   |-- global_analysis/
|   |   |-- country_alignment_scores.csv      # Pro-US alignment score per country
|   |   |-- country_clusters_overall.csv      # Cluster assignments (202 countries)
|   |   |-- cluster_switching_rates.csv       # Inter-presidency transition rates
|   |   |-- presidency_summary_metrics.csv    # Per-presidency statistics
|   |   |-- topic_alignment_by_presidency.csv # Topic-level alignment scores
|   |   |-- topic_summary_by_presidency.csv   # Aggregated topic statistics
|   |   |-- divisive_resolutions_*.csv        # Most divisive resolutions per presidency
|   |   |-- presidency_clusters_*.csv         # Cluster membership per presidency
|   |-- influence/
|       |-- influence_actors.csv              # Centrality and predictiveness metrics
|       |-- leader_followers_USA.csv          # Countries ranked by U.S. alignment
|       |-- leader_followers_CHN.csv          # Countries ranked by China alignment
|       |-- leader_followers_RUS.csv          # Countries ranked by Russia alignment
|-- figures/
|   |-- pca_*.png                             # PCA cluster visualizations per presidency
|   |-- pro_us_hist_*.png                     # Pro-US score distributions per presidency
|-- interactive_maps/
|   |-- un_alignment_interactive_map.html     # Interactive global alignment choropleth
|   |-- topic_influence_map.html              # Topic-based interactive map
|-- LICENSE
```

### Data Source

All voting records were obtained from the United Nations Digital Library (https://digitallibrary.un.org/), snapshot dated 2026-02-06. The dataset contains all recorded roll-call votes in the UN General Assembly from 1946 through December 2025. The analysis window is restricted to 1981-2025 (Reagan through Trump II) to ensure consistent country coverage.

### Methodology

1. **Vote Encoding:** Yes = +1, No = -1, Abstain = 0, Absent = NaN (excluded from pairwise computations).
2. **Alignment Score:** Pearson correlation between each country's vote vector and the reference power's vote vector across all resolutions within each presidency.
3. **Clustering:** K-means on PCA-reduced vote matrices (retaining 95% variance), with optimal k selected by silhouette score maximization.
4. **Topic Classification:** 5,694 resolutions classified into 10 substantive categories using keyword matching on 438 raw UN subject fields.
5. **Cluster Switching:** Percentage of countries that change cluster assignment at each presidential transition.

### Key Findings

1. The United States is the most isolated major power in the UNGA, with a pro-US mean ranging from +0.031 (Bush Sr, post-Cold War peak) to -0.171 (Trump II, the lowest recorded).
2. China has the highest global agreement rate on all ten topic categories, positioning itself as the de facto consensus power.
3. The U.S. achieves majority agreement only on Terrorism and Security (51.6%, based on 34 resolutions).
4. On Palestine (6.6%) and Decolonization (5.0%), fewer than 15 countries vote with the United States.
5. The Biden-to-Trump II transition produced the highest cluster switching rate in the dataset (97.4%), indicating near-total realignment.
6. Israel is the only country with a majority agreement rate with the United States (75.6%). The next closest ally, Micronesia, agrees 55.4% of the time.

### Requirements

```
pandas >= 1.5
numpy >= 1.23
scikit-learn >= 1.2
scipy >= 1.10
matplotlib >= 3.6
seaborn >= 0.12
networkx >= 3.0
python-louvain >= 0.16
```

### Citation

If you use this data or methodology, please cite:

```
Garriscalzada, A. (2026). Quantitative Analysis of United Nations General Assembly 
Voting Patterns (1981-2025): Global Alignment, Bloc Formation, and the Structural 
Isolation of the United States. GitHub repository.
```

### License

This project is licensed under the MIT License. The underlying UN voting data is in the public domain.
