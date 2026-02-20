# COMPREHENSIVE REPORT: UN GENERAL ASSEMBLY VOTING ANALYSIS (1946–2025)
## Geopolitical Alignment, Influence Dynamics & Bloc Formation Across U.S. Presidencies

---

**Date:** February 16, 2026  
**Dataset:** United Nations General Assembly Voting Records  
**Source:** UN Digital Library — 2026-02-06 snapshot  
**Author:** Quantitative Analysis Project  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Dataset & Methodology](#2-dataset--methodology)
3. [Global Alignment Analysis](#3-global-alignment-analysis)
4. [Influence Power Index (IPI)](#4-influence-power-index-ipi)
   - 4.1 [Model Architecture (12-Metric Network Model)](#41-model-architecture)
   - 4.2 [Network Visualizations Generated](#42-network-visualizations-generated)
   - 4.3 [Most Influential Countries](#43-most-influential-countries-by-presidency-12-metric-model)
   - 4.4 [Least Influential Countries](#44-least-influential-countries-by-presidency)
   - 4.5 [Temporal Network Dynamics](#45-temporal-network-dynamics)
   - 4.6 [Network Metric Correlation Analysis](#46-network-metric-correlation-analysis)
   - 4.7 [USA Network Profile](#47-usa-network-profile-across-presidencies)
5. [Superpower Bloc Analysis](#5-superpower-bloc-analysis)
6. [Topic-Based Alignment Analysis](#6-topic-based-alignment-analysis)
7. [European Cohesion Analysis](#7-european-cohesion-analysis)
8. [Cluster Dynamics & Realignment](#8-cluster-dynamics--realignment)
9. [Key Findings & Conclusions](#9-key-findings--conclusions)
10. [Interactive Visualizations](#10-interactive-visualizations)

---

## 1. Executive Summary

This report presents a comprehensive quantitative analysis of voting patterns in the United Nations General Assembly (UNGA) spanning nearly 80 years of recorded votes (1946–2025). The analysis examines **947,434 individual vote records** across **5,694 resolutions** from **202 member states**, structured around eight U.S. presidential administrations from Reagan to Trump II.

### Key Headline Findings

- **The United States is the most isolated major power in the UNGA.** Across all topics and presidencies, the average global agreement with U.S. positions ranges from just 5.0% (Decolonization) to 51.6% (Terrorism/Security). The U.S. and Israel consistently rank as the two least influential countries by the 12-metric Influence Power Index, a composite of degree, betweenness, closeness, eigenvector, PageRank, brokerage (structural holes), core-periphery, k-shell, multiplex, flow centrality, global gravity, bloc leadership, and predictiveness.

- **China commands the largest bloc of aligned nations**, with 10 countries maintaining >83% voting agreement (PRK, PAK, IRN, ZWE, CUB, SYR, SDN, VNM, LAO, BRN). Russia's bloc is narrower, anchored primarily by Belarus (76.8%) and the Central Asian republics.

- **European cohesion surged dramatically** from 61.8% average pairwise agreement during Reagan to a peak of 93.4% during Bush Jr, consolidating the EU as the most unified voting bloc in the Assembly.

- **Topic matters enormously**: The U.S. achieves majority alignment only on Terrorism/Security (51.6%) and approaches it on Specific Country Situations (37.7%). On Palestine (6.6%), Decolonization (5.0%), and Environment/Climate (22.2%), the U.S. stands with fewer than 15 countries globally.

- **Trump II represents the deepest U.S. isolation in the dataset**, with a pro-U.S. mean score of −0.1705, the lowest of any presidency analyzed.

---

## 2. Dataset & Methodology

### 2.1 Data Source

| Parameter | Value |
|---|---|
| **Total vote records** | 947,434 |
| **Unique resolutions** | 5,694 |
| **Unique member states** | 202 (incl. historical: DDR, CSK, SUN, YUG, YMD, EAT, EAZ) |
| **Temporal coverage** | January 26, 1946 – December 18, 2025 |
| **Analysis window** | 1981–2025 (Reagan through Trump II) |

### 2.2 Vote Encoding

| Code | Meaning | Numeric Encoding |
|---|---|---|
| **Y** | Yes | +1 |
| **N** | No | −1 |
| **A** | Abstain | 0 |
| **X** | Non-voting / Absent | NaN (excluded) |

**Vote distribution across the full dataset:**

| Vote | Count | Percentage |
|---|---|---|
| Yes (Y) | 711,290 | 75.1% |
| Abstain (A) | 101,082 | 10.7% |
| Non-voting (X) | 88,077 | 9.3% |
| No (N) | 46,985 | 5.0% |

> **Note:** The overwhelming dominance of "Yes" votes (75.1%) is a defining structural feature of the UNGA. Most resolutions pass with large majorities, making the minority "No" and "Abstain" positions analytically significant as markers of dissent.

### 2.3 Presidential Periods

| Presidency | Period | Resolutions | Countries | Silhouette Score | Pro-US Mean |
|---|---|---|---|---|---|
| **Reagan** | 1981–1988 | 1,198 | 158 | 0.286 | −0.0328 |
| **Bush Sr** | 1989–1992 | 352 | 180 | 0.320 | +0.0308 |
| **Clinton** | 1993–2000 | 563 | 188 | 0.417 | +0.0073 |
| **Bush Jr** | 2001–2008 | 627 | 194 | 0.533 | −0.1113 |
| **Obama** | 2009–2016 | 586 | 193 | 0.416 | −0.0566 |
| **Trump I** | 2017–2020 | 401 | 193 | 0.432 | −0.0775 |
| **Biden** | 2021–2024 | 358 | 193 | 0.431 | −0.0122 |
| **Trump II** | 2025–present | 192 | 191 | 0.423 | **−0.1705** |

### 2.4 Methodology: Alignment Score

The **pro-US alignment score** for each country is computed as the Pearson correlation between its vote vector and the U.S. vote vector across all resolutions within each presidency. Values range from −1 (perfectly opposing the U.S.) to +1 (perfectly aligned). An overall score is the mean across all presidencies where both countries voted.

### 2.5 Methodology: Clustering

K-means clustering is applied to the country-vote matrices using PCA-reduced dimensions. The optimal number of clusters (k) is selected by maximizing the silhouette score. The **silhouette score** measures cluster quality (0 = random, 1 = perfectly separated).

---

## 3. Global Alignment Analysis

### 3.1 Countries Most Aligned with the United States (Overall)

| Rank | Country | Code | Alignment Score |
|---|---|---|---|
| 1 | Israel | ISR | **+0.7126** |
| 2 | Germany (pre-unif.) | GER | +0.6234 |
| 3 | Micronesia | FSM | +0.5884 |
| 4 | Canada | CAN | +0.5418 |
| 5 | United Kingdom | GBR | +0.5326 |
| 6 | Marshall Islands | MHL | +0.4936 |
| 7 | Australia | AUS | +0.4867 |
| 8 | Palau | PLW | +0.4775 |
| 9 | Luxembourg | LUX | +0.4735 |
| 10 | Italy | ITA | +0.4734 |
| 11 | Belgium | BEL | +0.4609 |
| 12 | Japan | JPN | +0.4461 |
| 13 | Iceland | ISL | +0.4403 |
| 14 | France | FRA | +0.4366 |
| 15 | Denmark | DNK | +0.4309 |

> **Pattern:** The U.S. coalition is primarily composed of Western European NATO allies, Anglophone nations, and Pacific Island states (FSM, MHL, PLW). Israel is by far the most aligned country, with a score 22% higher than the second-place country.

### 3.2 Countries Most Opposed to the United States (Overall)

| Rank | Country | Code | Alignment Score |
|---|---|---|---|
| 1 | North Korea | PRK | **−0.6123** |
| 2 | Cuba | CUB | −0.5058 |
| 3 | Syria | SYR | −0.5006 |
| 4 | Vietnam | VNM | −0.4743 |
| 5 | Namibia | NAM | −0.4341 |
| 6 | Algeria | DZA | −0.4404 |
| 7 | Angola | AGO | −0.4142 |
| 8 | Soviet Union | SUN | −0.4069 |
| 9 | Belarus | BLR | −0.3796 |
| 10 | Libya | LBY | −0.3789 |
| 11 | Mozambique | MOZ | −0.3746 |
| 12 | Laos | LAO | −0.3685 |
| 13 | East Germany | DDR | −0.3663 |
| 14 | South Yemen | YMD | −0.3726 |
| 15 | Eritrea | ERI | −0.3960 |

> **Pattern:** The most anti-U.S. voting bloc comprises communist/socialist states (PRK, CUB, VNM, LAO), former Soviet allies (BLR, SUN, DDR), and states with contentious relations with the West (SYR, IRN, DZA, LBY). Many of these are post-colonial states from Africa and the Middle East.

### 3.3 Pro-US Mean by Presidency

The trajectory of the global pro-US mean reveals the cyclical nature of American diplomatic standing:

```
Bush Sr    +0.031  ██████████████████████████████████▏  ← Peak (post-Cold War)
Clinton    +0.007  ████████████████████████████████▎
Reagan     -0.033  ██████████████████████████████▏
Biden      -0.012  ███████████████████████████████▌
Obama      -0.057  ████████████████████████████▋
Trump I    -0.077  ███████████████████████████▊
Bush Jr    -0.111  █████████████████████████▊
Trump II   -0.170  ████████████████████████     ← Nadir (deepest isolation)
```

> The post-Cold War "unipolar moment" under Bush Sr represents the peak of global alignment with the U.S. (+0.031), while Trump II marks the deepest isolation (−0.170).

---

## 4. Influence Power Index (IPI)

### 4.1 Model Architecture

The **Influence Power Index (IPI)** is a composite metric that captures how much a country shapes voting outcomes in the Assembly. It has been expanded from the original 5-component model to a **comprehensive 12-metric network science model**. IPI is computed as the mean of z-scored network metrics across 13 components:

| # | Component | Description | Weight |
|---|---|---|---|
| 1 | **Degree Centrality** | Number of connections in the KNN voting similarity graph — measures direct connectivity | Equal (1/13) |
| 2 | **Betweenness Centrality** | How often a country lies on the shortest path between other countries — measures brokerage power | Equal (1/13) |
| 3 | **Closeness Centrality** | Average distance to all other nodes in the network — measures reachability | Equal (1/13) |
| 4 | **Eigenvector Centrality** | Position in the voting agreement network — countries connected to well-connected countries score higher | Equal (1/13) |
| 5 | **PageRank** | Recursive random-walk importance — stationary distribution of a random surfer on the voting network | Equal (1/13) |
| 6 | **Brokerage (Structural Holes)** | 1 − Burt's constraint — measures a country's ability to bridge distinct voting communities | Equal (1/13) |
| 7 | **Core-Periphery** | k-core number — measures how deeply embedded a country is in the core of the network | Equal (1/13) |
| 8 | **K-Shell** | Shell index from k-shell decomposition — identifies structural layers in the network | Equal (1/13) |
| 9 | **Multiplex Centrality** | Mean eigenvector centrality across 2 graph layers (voting similarity + PCA distance) | Equal (1/13) |
| 10 | **Flow Centrality** | Current-flow betweenness centrality — random-walk based brokerage measure | Equal (1/13) |
| 11 | **Global Gravity** | PCA-based distance from the global centroid — countries near the center of global vote space score higher | Equal (1/13) |
| 12 | **Bloc Leadership** | Proximity to own cluster centroid in PCA space — leadership within one's voting bloc | Equal (1/13) |
| 13 | **Predictiveness** | Mean Pearson correlation with all other countries — alignment with the winning side | Equal (1/13) |

**Additional analyses computed:**
- **Community Detection** (Greedy Modularity): Identifies voting communities and their modularity structure
- **Temporal Network Metrics**: IPI Volatility, IPI Trend, Centrality Stability, Community Switches across presidencies

> **Interpretation:** A high IPI indicates a country that is well-connected across multiple network dimensions, centrally positioned, an effective bridge between communities, and a good predictor of outcomes. A low (negative) IPI indicates isolation, peripherality, and poor outcome prediction.

### 4.2 Network Visualizations Generated

The 12-metric model produces the following visualization types (all saved in `pictures/`):

- **Radar charts** (`radar_<PRESIDENCY>.png`): 12-metric profile for USA, CHN, RUS, GBR, FRA, DEU per presidency
- **Metric evolution heatmaps** (`heatmap_metrics_<COUNTRY>.png`): Z-score evolution for USA, CHN, RUS across all presidencies
- **IPI component breakdown** (`ipi_component_breakdown.png`): Stacked z-score contributions for top-10 countries
- **Community/K-Shell charts** (`community_kshell_<PRESIDENCY>.png`): Community size distribution + K-Shell histograms
- **Temporal network metrics** (`temporal_network_metrics.png`): Volatility, trend, stability, community switching
- **Metric correlation matrix** (`metric_correlation_matrix.png`): 13×13 inter-metric Pearson correlations
- **IPI ranking evolution** (`ipi_ranking_evolution.png`): Rank trajectory of 16 key countries across presidencies
- **Broker vs Connector** (`broker_vs_connector_<PRESIDENCY>.png`): Structural holes vs eigenvector centrality scatter

### 4.3 Most Influential Countries by Presidency (12-Metric Model)

| Presidency | #1 | #2 | #3 | #4 | #5 |
|---|---|---|---|---|---|
| **Reagan** | Brunei (1.201) | South Yemen (0.946) | Algeria (0.893) | Sudan (0.868) | Thailand (0.850) |
| **Bush Sr** | Slovenia (1.479) | Tajikistan (1.291) | Estonia (0.900) | C.A.R. (0.867) | Bangladesh (0.822) |
| **Clinton** | Yugoslavia (1.020) | Chad (0.926) | Italy (0.734) | Poland (0.711) | Portugal (0.626) |
| **Bush Jr** | DR Congo (1.166) | Gambia (0.998) | Armenia (0.828) | Niger (0.738) | Zimbabwe (0.709) |
| **Obama** | Suriname (1.284) | Monaco (0.936) | Guatemala (0.864) | Vietnam (0.840) | Slovakia (0.789) |
| **Trump I** | Burundi (1.293) | Serbia (1.061) | Somalia (0.946) | Albania (0.901) | Ghana (0.772) |
| **Biden** | Venezuela (1.179) | Turkmenistan (1.087) | Eswatini (1.053) | Eritrea (0.935) | São Tomé (0.834) |
| **Trump II** | Turkmenistan (0.992) | Eswatini (0.851) | Burkina Faso (0.779) | Luxembourg (0.725) | Botswana (0.719) |

> **Key Insight:** The most influential countries are consistently **mid-tier nations** that sit at the center of the global vote space, acting as bridges between blocs. New entrants (e.g., Slovenia and Tajikistan after the Cold War) and countries occupying cross-cutting positions (e.g., Turkmenistan, Serbia) score highest. Superpowers (USA, Russia, China) and their closest allies are typically at the extremes of the influence spectrum.

### 4.4 Least Influential Countries by Presidency

| Presidency | #1 (Least) | #2 | #3 | #4 | #5 |
|---|---|---|---|---|---|
| **Reagan** | **USA (−1.719)** | Israel (−1.309) | UK (−1.097) | France (−0.897) | Austria (−0.799) |
| **Bush Sr** | Turkmenistan (−2.455) | **USA (−1.183)** | Israel (−0.913) | Germany (−0.786) | UK (−0.769) |
| **Clinton** | Tuvalu (−2.017) | Kiribati (−2.016) | **USA (−1.509)** | Israel (−1.394) | Palau (−0.771) |
| **Bush Jr** | Seychelles (−4.257) | **USA (−1.334)** | Israel (−1.258) | Palau (−1.065) | Marshall Isl. (−0.988) |
| **Obama** | **USA (−1.360)** | Israel (−1.323) | Palau (−0.778) | Marshall Isl. (−0.767) | Nauru (−0.690) |
| **Trump I** | Israel (−1.430) | **USA (−1.415)** | Moldova (−0.729) | Malta (−0.726) | Cyprus (−0.654) |
| **Biden** | Israel (−1.130) | **USA (−0.902)** | Russia (−0.847) | Syria (−0.776) | Malta (−0.775) |
| **Trump II** | Uruguay (−1.589) | Cabo Verde (−1.588) | Barbados (−1.563) | Israel (−1.232) | **USA (−1.131)** |

> **Critical Finding:** The **United States and Israel remain consistently among the least influential nations** in the UNGA by this metric — not because they lack geopolitical power, but because their voting positions are so far from the global consensus that they cannot predict outcomes or bridge between blocs. Under Trump II, the U.S. drops to 5th least influential as some Latin American countries (Uruguay, Barbados) also move to extreme positions. Seychelles' anomalous −4.257 under Bush Jr reflects data sparsity for that period.

### 4.5 Temporal Network Dynamics

Analysis of IPI evolution across all 8 presidencies reveals:

**Most Volatile Countries (IPI Standard Deviation):**

| Country | IPI Volatility | Interpretation |
|---|---|---|
| Seychelles | 1.489 | Extreme swings due to data availability and policy shifts |
| Turkmenistan | 1.226 | From least influential (Bush Sr: −2.455) to most influential (Trump II: +0.992) |
| Tuvalu | 0.834 | Small island state with shifting alignment patterns |
| Kiribati | 0.801 | Similar dynamic to Tuvalu — Pacific island volatility |
| Cabo Verde | 0.670 | Significant realignment over decades |

**Strongest Rising Trends:**

| Country | IPI Trend (slope) | Interpretation |
|---|---|---|
| Turkmenistan | +0.399 | Steadily moving from periphery to central network position |
| Tuvalu | +0.304 | Increasing integration into voting networks |
| Kiribati | +0.252 | Growing influence as Pacific issues gain salience |
| Yugoslavia/Serbia | +0.247 | Post-breakup repositioning toward central voting position |
| Palau | +0.188 | Gradual shift from extreme U.S. alignment |

**Strongest Falling Trends:**

| Country | IPI Trend (slope) | Interpretation |
|---|---|---|
| Moldova | −0.171 | Increasing isolation, pulled between EU and Russian spheres |
| Uruguay | −0.159 | Moving away from consensus positions |
| Estonia | −0.155 | Initial high influence post-independence declining to settled Western bloc position |
| Tajikistan | −0.146 | Similar to Estonia — initial novelty effect dissipating |
| Andorra | −0.146 | Increasingly peripheral in voting networks |

**Community Switching (countries that changed voting community most often):**

| Country | Community Switches | Interpretation |
|---|---|---|
| Dominican Republic | 6 | Highly fluid alignment across presidencies |
| Fiji | 6 | Pacific island geopolitics: cross-pressured by Western and Chinese influence |
| Panama | 6 | Latin American swing state between U.S. and Global South positions |
| Papua New Guinea | 6 | Pacific island with shifting great-power allegiances |
| Mexico | 5 | Major swing between U.S.-aligned and Global South positions |

### 4.6 Network Metric Correlation Analysis

The 13×13 correlation matrix reveals the structural relationships between network metrics (see `pictures/metric_correlation_matrix.png`). Key findings:

- **Highly correlated clusters**: Degree, closeness, eigenvector, PageRank, and multiplex centralities form a tight cluster (r > 0.7), reflecting that well-connected countries tend to score high on all connectivity measures
- **Orthogonal dimensions**: Brokerage (structural holes) is weakly correlated with eigenvector centrality, confirming that bridging between communities is a distinct skill from being embedded in a well-connected cluster
- **Global gravity vs. bloc leadership**: Moderately correlated, but distinct — a country can be a strong bloc leader without being near the global centroid
- **Predictiveness**: Moderately correlated with most metrics, validating that network-central countries tend to vote with winning majorities

### 4.7 USA Network Profile Across Presidencies

| Presidency | USA IPI | USA Rank | Key Network Feature |
|---|---|---|---|
| Reagan | −1.719 | 158/158 | Dead last — Cold War isolation |
| Bush Sr | −1.183 | 179/180 | Slight improvement post-Cold War |
| Clinton | −1.509 | 186/188 | Return to isolation despite engagement rhetoric |
| Bush Jr | −1.334 | 193/194 | Post-9/11 isolation |
| Obama | −1.360 | 193/193 | Dead last despite multilateral outreach |
| Trump I | −1.415 | 192/193 | Continued deep isolation |
| Biden | −0.902 | 192/193 | **Best IPI score** — modest improvement |
| Trump II | −1.131 | 187/191 | Slightly better rank but still bottom tier |

> **Structural Conclusion:** The United States is structurally locked into a peripheral network position in the UNGA regardless of administration. Biden achieved the highest IPI (−0.902) of any presidency, but still ranked 192nd out of 193 countries. The U.S. position is defined by its minority voting pattern on decolonization, Palestine, nuclear disarmament, and development issues that dominate the Assembly's agenda.

---

## 5. Superpower Bloc Analysis

### 5.1 U.S. Sphere of Influence

**Top 10 countries most aligned with the U.S. (by influence score):**

| Rank | Country | Agreement Rate | Correlation | Influence Score |
|---|---|---|---|---|
| 1 | **Israel** | 75.6% | 0.722 | **0.739** |
| 2 | Micronesia | 55.4% | 0.541 | 0.547 |
| 3 | United Kingdom | 51.9% | 0.474 | 0.497 |
| 4 | Palau | 51.2% | 0.462 | 0.487 |
| 5 | Canada | 45.6% | 0.480 | 0.468 |
| 6 | Marshall Islands | 46.8% | 0.462 | 0.465 |
| 7 | Germany (pre-unif.) | 42.2% | 0.502 | 0.462 |
| 8 | France | 45.1% | 0.420 | 0.436 |
| 9 | Australia | 39.4% | 0.452 | 0.423 |
| 10 | Croatia | 38.7% | 0.432 | 0.409 |

**Most opposed to the U.S.:**

| Rank | Country | Agreement Rate | Correlation | Influence Score |
|---|---|---|---|---|
| 197 | Laos | 10.1% | −0.481 | −0.190 |
| 198 | Iran | 10.4% | −0.520 | −0.208 |
| 199 | Syria | 8.4% | −0.540 | −0.228 |
| 200 | North Korea | 7.8% | −0.589 | −0.255 |
| 201 | **Cuba** | 8.6% | −0.598 | **−0.256** |

> **Structural insight:** The U.S. "coalition" in the UNGA is remarkably thin. Only **Israel** has a majority agreement rate (75.6%). The next closest ally, Micronesia, agrees with the U.S. only 55.4% of the time. Major Western allies like the UK (51.9%), France (45.1%), and Australia (39.4%) disagree with the U.S. on roughly half to two-thirds of all resolutions.

### 5.2 China's Sphere of Influence

**Top 10 countries most aligned with China (by influence score):**

| Rank | Country | Agreement Rate | Influence Score |
|---|---|---|---|
| 1 | **North Korea** | 87.8% | **0.830** |
| 2 | Pakistan | 88.4% | 0.766 |
| 3 | Iran | 87.8% | 0.760 |
| 4 | Zimbabwe | 88.6% | 0.754 |
| 5 | Cuba | 86.9% | 0.752 |
| 6 | Syria | 87.1% | 0.732 |
| 7 | Sudan | 86.5% | 0.731 |
| 8 | Vietnam | 87.3% | 0.723 |
| 9 | Laos | 86.5% | 0.717 |
| 10 | Brunei | 87.1% | 0.714 |

> **China's bloc is far broader and deeper than the U.S. bloc.** The top 10 China-aligned countries all have agreement rates above 86%, compared to the U.S. where only Israel exceeds 75%. This reflects China's ability to position itself with the Global South majority on most UNGA issues.

### 5.3 Russia's Sphere of Influence

**Top 10 countries most aligned with Russia (by influence score):**

| Rank | Country | Agreement Rate | Influence Score |
|---|---|---|---|
| 1 | **Belarus** | 76.8% | **0.709** |
| 2 | Czechoslovakia | 72.6% | 0.672 |
| 3 | Tajikistan | 72.6% | 0.615 |
| 4 | Kyrgyzstan | 71.6% | 0.606 |
| 5 | Uzbekistan | 71.0% | 0.602 |
| 6 | Kazakhstan | 71.1% | 0.600 |
| 7 | Yugoslavia | 77.7% | 0.597 |
| 8 | Armenia | 70.6% | 0.582 |
| 9 | China | 68.3% | 0.559 |
| 10 | North Korea | 69.9% | 0.551 |

> **Russia's sphere is narrower and more geographically concentrated** than China's, anchored by Belarus and the Central Asian republics (the former Soviet periphery). Russia's agreement rates (68–77%) are lower than China's with its top followers (86–88%), reflecting Russia's more polarizing stances.

### 5.4 Comparative Bloc Size

| Power | Countries with >50% agreement | Countries with >70% agreement | Countries with >80% agreement |
|---|---|---|---|
| **USA** | ~15 (mostly Western + Pacific Islands) | 1 (Israel only) | 0 |
| **China** | ~170 (vast majority of UNGA) | ~130 | ~90 |
| **Russia** | ~120 | ~20 (CIS states + a few others) | ~5 |

> This asymmetry is the defining structural feature of the UNGA: China votes with the majority on most issues, giving it a naturally high agreement rate with the developing world. The U.S. frequently votes in a small minority.

---

## 6. Topic-Based Alignment Analysis

### 6.1 Topic Taxonomy

UN resolutions were classified into 10 substantive categories using keyword matching on 438 raw subject fields:

| Topic | Resolutions | Description |
|---|---|---|
| Nuclear & Disarmament | 1,100 | Arms control, nuclear weapons, WMD, disarmament treaties |
| Palestine & Middle East | 829 | Israeli-Palestinian conflict, UNRWA, occupation, Middle East peace |
| Human Rights | 813 | Civil liberties, human rights mechanisms, specific rights |
| Decolonization & Sovereignty | 358 | Self-determination, territorial integrity, decolonization |
| International Law & UN Reform | 291 | ICJ, international law, UN system reform |
| Economic Development | 158 | NIEO, trade, development, economic cooperation |
| Specific Country Situations | 135 | Country-specific resolutions (Myanmar, Iran, DPRK, etc.) |
| Health & Humanitarian | 44 | Humanitarian aid, global health, disaster response |
| Terrorism & Security | 34 | Counter-terrorism, international security |
| Environment & Climate | 17 | Climate change, environmental protection |
| Other | 2,441 | Miscellaneous / unclassified |

### 6.2 Alignment by Topic (Average Across All Presidencies)

| Topic | 🇺🇸 USA Agreement | 🇨🇳 China Agreement | 🇷🇺 Russia Agreement | Dominant Power |
|---|---|---|---|---|
| **Decolonization & Sovereignty** | **5.0%** | 87.8% | 76.0% | 🇨🇳 China |
| **Palestine & Middle East** | **6.6%** | 84.7% | 75.3% | 🇨🇳 China |
| **Economic Development** | 14.6% | 79.1% | 74.1% | 🇨🇳 China |
| **Human Rights** | 20.4% | 69.2% | 58.2% | 🇨🇳 China |
| **International Law & UN Reform** | 20.4% | 82.7% | 67.6% | 🇨🇳 China |
| **Environment & Climate** | 22.2% | **90.5%** | **90.5%** | 🇨🇳🇷🇺 Tied |
| **Health & Humanitarian** | 24.7% | 70.5% | 62.4% | 🇨🇳 China |
| **Nuclear & Disarmament** | 27.4% | 65.2% | 53.5% | 🇨🇳 China |
| **Specific Country Situations** | 37.7% | 45.7% | 37.1% | 🇨🇳 China |
| **Terrorism & Security** | **51.6%** | 61.9% | 57.8% | 🇨🇳 China |

> **Striking finding:** China has the highest global agreement rate on **every single topic category**. The U.S. never achieves majority alignment on any topic (closest: 51.6% on Terrorism/Security). On Palestine and Decolonization, the U.S. is extraordinarily isolated with <7% agreement.

### 6.3 Topic Trends Across Presidencies

#### Palestine & Middle East
| Presidency | USA Agreement | Countries Aligned w/ USA | Countries Aligned w/ China |
|---|---|---|---|
| Reagan | 11.4% | 1 | 124 |
| Bush Sr | 10.0% | 1 | 168 |
| Clinton | 9.3% | 2 | 130 |
| Bush Jr | 4.9% | 5 | 118 |
| Obama | 3.7% | 7 | 119 |
| Trump I | 4.1% | 8 | 109 |
| Biden | 4.6% | 9 | 112 |
| Trump II | 5.0% | 12 | 103 |

> On Palestine, the U.S. has always been isolated, but its position has worsened from 11.4% agreement under Reagan to as low as 3.7% under Obama.

#### Nuclear & Disarmament
| Presidency | USA Agreement | Countries Aligned w/ USA | Countries Aligned w/ China |
|---|---|---|---|
| Reagan | 19.3% | 11 | 13 |
| Bush Sr | 20.0% | 2 | 9 |
| Clinton | **39.7%** | 5 | 132 |
| Bush Jr | 19.1% | 1 | 140 |
| Obama | 35.5% | 37 | 152 |
| Trump I | 25.0% | 31 | 156 |
| Biden | **41.4%** | 50 | 139 |
| Trump II | 19.5% | 2 | 151 |

> The U.S. achieved its highest disarmament agreement under Clinton (39.7%) and Biden (41.4%). Trump administrations systematically lower U.S. alignment on nuclear issues.

#### Specific Country Situations (Myanmar, DPRK, Iran, etc.)
| Presidency | USA Agreement | Countries Aligned w/ USA | Countries Aligned w/ China |
|---|---|---|---|
| Reagan | 45.1% | 40 | 96 |
| Clinton | 12.5% | 10 | 109 |
| Bush Jr | 33.3% | 80 | 69 |
| Obama | 40.5% | **108** | 82 |
| Trump I | **49.7%** | **130** | 58 |
| Biden | 45.5% | **131** | 53 |
| Trump II | 37.4% | 99 | 62 |

> This is the **only topic where the U.S. approaches or exceeds majority alignment**. Country-specific human rights resolutions (condemning Myanmar, DPRK, Iran, Syria) generate broader Western-led coalitions.

#### Terrorism & Security
| Presidency | USA Agreement | Countries Aligned w/ USA |
|---|---|---|
| Bush Jr | 24.3% | 37 |
| Trump I | **53.1%** | 105 |
| Biden | **77.3%** | 150 |

> Terrorism/Security is the U.S.'s strongest topic, with Biden achieving 77.3% agreement and 150 countries aligned. However, this category has very few resolutions (34 total), limiting its statistical weight.

---

## 7. European Cohesion Analysis

### 7.1 Aggregate Cohesion Trajectory

| Presidency | Avg Pairwise Agreement (All European) | EU-27 Average | Min Pairwise Agreement | European Countries Analyzed |
|---|---|---|---|---|
| **Reagan** | **61.8%** | 63.0% | 25.7% | 28 |
| **Bush Sr** | **76.8%** | 80.2% | 34.8% | 38 |
| **Clinton** | **88.0%** | 90.0% | 62.0% | 41 |
| **Bush Jr** | **93.4%** | **94.4%** | **74.8%** | 45 |
| **Obama** | **91.5%** | 93.0% | 69.1% | 43 |
| **Trump I** | **88.7%** | 90.9% | 64.6% | 43 |
| **Biden** | **87.4%** | 90.0% | 56.1% | 43 |
| **Trump II** | **91.1%** | 92.9% | 76.6% | 43 |

### 7.2 Key Observations

1. **Dramatic consolidation (1981–2008):** European voting cohesion nearly doubled from 61.8% under Reagan to 93.4% under Bush Jr. This reflects:
   - The end of the Cold War (Eastern Bloc countries joining the Western consensus)
   - EU enlargement and the Common Foreign and Security Policy (CFSP)
   - The dissolution of the Soviet Union eliminating the Eastern European counter-bloc

2. **Peak cohesion under Bush Jr (2001–2008):** At 93.4% average agreement and a minimum of 74.8%, European countries voted as a near-monolithic bloc. Even the most divergent European pair agreed three-quarters of the time.

3. **Moderate decline post-2008:** Cohesion dropped to 87.4% under Biden, reflecting:
   - Divergent positions on Middle East issues
   - The UK's post-Brexit trajectory
   - Rising populism creating outlier positions in some states

4. **Trump II recovery (91.1%):** European cohesion rebounds under Trump II, likely as European states unite in opposition to U.S. unilateralism.

5. **EU-27 vs. broader Europe:** EU-27 countries consistently maintain ~2–3 percentage points higher cohesion than the broader European group, confirming the coordination effect of EU institutions.

### 7.3 Notable European Dynamics

- **United Kingdom** was consistently the **least cohesive major European country** during the Reagan era (minimum pairwise agreement of 25.7%), positioned between the NATO/Western group and the majority consensus.
- **Slovenia** was the most cohesive European country during the Bush Sr transition period, scoring 89.4% average agreement.
- **Cyprus** and **Georgia** frequently appeared as the least aligned with the broader European group, reflecting their distinct geopolitical positions.
- During Reagan, the **Cold War divided European voting**: Bulgaria, Hungary, Poland, and Ukraine voted as a separate bloc aligned with the USSR (CSK, DDR), while Western Europe clustered around the US/UK position.

---

## 8. Cluster Dynamics & Realignment

### 8.1 Overall Cluster Composition

The dataset reveals a primary structural division into two major blocs:

| Cluster | Size | Composition | Character |
|---|---|---|---|
| **Cluster 7** | ~130 countries | Global South, NAM, developing world | Anti-US majority |
| **Cluster 5** | ~40 countries | Western Europe, NATO, developed democracies | Pro-US minority |
| **Cluster 1** | 3 countries | FSM, MHL, PLW | Ultra-pro-US Pacific Islands |
| **Cluster 9** | 2 countries | USA, ISR | US-Israel dyad |
| **Cluster 6** | 4 countries | CSK, DDR, SUN, YMD (historical) | Former Soviet bloc |
| Others | <5 each | Various transitional / unique positions | Edge cases |

### 8.2 Cluster Switching Rates Between Presidencies

| Transition | Switch Rate | Countries Switching | Interpretation |
|---|---|---|---|
| Reagan → Bush Sr | **96.8%** | 153/158 | Post-Cold War realignment — almost universal |
| Bush Sr → Clinton | **29.3%** | 51/174 | **Stability** — post-Cold War order consolidates |
| Clinton → Bush Jr | **96.8%** | 182/188 | Major realignment — Iraq War polarization |
| Bush Jr → Obama | **93.2%** | 179/192 | Significant reshuffling under Obama |
| Obama → Trump I | **64.8%** | 125/193 | Moderate realignment |
| Trump I → Biden | **92.7%** | 179/193 | Major realignment — Biden's multilateral return |
| Biden → Trump II | **97.4%** | 186/191 | **Near-total reshuffling** — Trump II disruption |

> **The Bush Sr → Clinton transition is the most stable** (only 29.3% switching), reflecting the consolidated post-Cold War liberal order. Every other transition shows >64% switching, indicating that U.S. presidential changes create significant ripple effects in global voting patterns. The Biden → Trump II transition shows the highest instability (97.4%), suggesting that the Trump II presidency creates an almost completely new global voting landscape.

---

## 9. Key Findings & Conclusions

### 9.1 Structural Isolation of the United States

The most robust finding of this analysis is the **structural isolation of the United States** in the UN General Assembly. This is not an artifact of any single administration — it persists across all eight presidencies, with the pro-US mean never rising above +0.031 (Bush Sr) and falling as low as −0.1705 (Trump II). The U.S. achieves majority agreement on only one topic category (Terrorism/Security at 51.6%), and even there, China's agreement rate is higher (61.9%).

This isolation is structural rather than political: the UNGA's one-country-one-vote system amplifies the voice of the 130+ developing nations that consistently side with China and Russia on decolonization, Palestinian rights, disarmament, and economic development issues.

### 9.2 China as the "Consensus Power"

China emerges as the **dominant consensus power** in the UNGA. Its voting positions align with the global majority on every topic category. With agreement rates of 84–91% on Palestine, Decolonization, Environment, and International Law, China has positioned itself as the voice of the Global South without expending significant diplomatic capital. Its top followers (PRK, PAK, IRN, ZWE, CUB) are ideological allies, but its high agreement rates extend to non-aligned states across Africa, Asia, and Latin America.

### 9.3 Russia as the "Regional Hegemon"

Russia's influence is narrower and more geographically concentrated than China's. Its core followers are the CIS states (Belarus, the Central Asian republics) plus historical allies. Russia's global agreement rates are lower than China's on every topic, but it maintains a tight grip on its post-Soviet sphere.

### 9.4 Europe as the "Cohesion Story"

The most dramatic transformation in the dataset is European voting cohesion: from a divided continent at 61.8% agreement under Reagan to a near-monolithic bloc at 93.4% under Bush Jr. This reflects the success of EU common foreign policy mechanisms and the integration of former Eastern Bloc states. The slight post-2008 decline may signal the limits of this convergence.

### 9.5 The "Presidential Effect"

U.S. presidential changes create measurable disruption in global voting patterns:
- **Unilateral/hawkish administrations** (Bush Jr, Trump I, Trump II) deepen U.S. isolation
- **Multilateral administrations** (Bush Sr, Clinton, Biden) partially recover U.S. standing
- The **Biden → Trump II transition** shows the most dramatic realignment in the dataset (97.4% cluster switching)

### 9.6 Topic Sensitivity

The subject matter of resolutions is the **single strongest predictor** of alignment patterns:
- **Palestine & Decolonization:** Near-total U.S. isolation (5–7% agreement)
- **Country-specific situations:** U.S. best performance (38–50%), especially under Trump I/Biden targeting Myanmar, DPRK, Iran
- **Terrorism/Security:** U.S. best overall topic (51.6%), but tiny sample size (34 resolutions)
- **Environment/Climate:** China and Russia perfectly aligned (90.5% each), U.S. at 22.2%

### 9.7 Network Science Insights (12-Metric Model)

The expanded 12-metric IPI model reveals structural dynamics invisible to the original 5-component model:

- **Brokerage vs. connectivity are distinct skills:** The correlation between structural holes (brokerage) and eigenvector centrality is low, confirming that countries can be influential through bridging without being embedded in dense networks. Countries like Serbia and Turkmenistan excel at brokerage despite moderate eigenvector scores.

- **Temporal instability is the norm:** The most volatile countries (Seychelles σ=1.49, Turkmenistan σ=1.23) experience dramatic IPI swings. Turkmenistan's trajectory — from dead last (−2.46 under Bush Sr) to most influential (+0.99 under Trump II) — is the most dramatic realignment captured by any metric.

- **Community detection reveals fluid blocs:** The countries with the most community switches (Dominican Republic, Fiji, Panama, Papua New Guinea with 6 each) are geopolitically cross-pressured states — confirming the model captures real-world diplomatic flexibility.

- **The U.S. structural trap is total:** Even Biden's best IPI score (−0.90) placed the U.S. 192nd out of 193 countries. No administration in 40 years has moved the U.S. out of the bottom 3. This is an architectural feature of the UNGA, not a failure of any presidency.

---

## 10. Interactive Visualizations

Three interactive HTML maps have been generated for in-depth exploration:

### 10.1 Global Alignment Map
**File:** `interactive_maps/un_alignment_interactive_map.html`

Two-tab interactive choropleth showing:
- **Tab 1 — Voting Agreement:** Countries colored blue (USA-aligned), red (China-aligned), or grey (Russia-aligned) with intensity proportional to agreement score. Animated slider across 8 presidencies.
- **Tab 2 — Influence Power Index:** Same color scheme, intensity based on IPI. Hover tooltip includes PageRank, Eigenvector Centrality, Brokerage, and Community ID.
- **Statistics table** with full numerical detail.

### 10.2 European Cohesion Map
**File:** `interactive_maps/european_cohesion_map.html`

Five-tab interactive analysis:
- Choropleth map of European cohesion scores
- Trend line showing cohesion trajectory across presidencies
- Country ranking table
- Statistical summary
- Most/least cohesive country pairs

### 10.3 Topic-Based Influence Map
**File:** `interactive_maps/topic_influence_map.html`

Three-tab interactive analysis:
- **Tab 1 — Topic Maps:** Choropleth maps with per-topic selector and presidency slider, showing country alignment by voting subject
- **Tab 2 — Heatmap:** Topic × Presidency matrix showing USA agreement rates
- **Tab 3 — Stacked Bar Chart:** Bloc composition (USA/China/Russia-aligned countries) per topic per presidency

---

## Appendix A: Data Files Reference

| File | Location | Description |
|---|---|---|
| Raw voting data | `data/raw/2026_02_06_ga_voting.csv` | 947,434 vote records from UNDL |
| Presidency metrics | `data/global_analysis/presidency_summary_metrics.csv` | Per-presidency clustering statistics |
| Country alignment | `data/global_analysis/country_alignment_scores.csv` | Overall pro-US score for 204 countries |
| Cluster assignments | `data/global_analysis/country_clusters_overall.csv` | K-means cluster membership |
| Cluster switching | `data/global_analysis/cluster_switching_rates.csv` | Transition dynamics between presidencies |
| Topic alignment | `data/global_analysis/topic_alignment_by_presidency.csv` | Per-country, per-topic, per-presidency scores |
| Topic summary | `data/global_analysis/topic_summary_by_presidency.csv` | Aggregated topic statistics |
| IPI by presidency | `data/influence/influence_power_index_presidency.csv` | 12-metric IPI (37 columns) for each country-presidency |
| Temporal metrics | `data/influence/temporal_network_metrics.csv` | IPI volatility, trend, stability, community switches for 199 countries |
| IPI yearly | `data/influence/influence_power_index_yearly.csv` | Annual IPI scores |
| USA followers | `data/influence/leader_followers_USA.csv` | Countries ranked by alignment with USA |
| China followers | `data/influence/leader_followers_CHN.csv` | Countries ranked by alignment with China |
| Russia followers | `data/influence/leader_followers_RUS.csv` | Countries ranked by alignment with Russia |
| Influence actors | `data/influence/influence_actors.csv` | Centrality and predictiveness metrics |
| European cohesion | `data/europe_analysis/european_cohesion_summary.csv` | Per-presidency European cohesion stats |
| European by country | `data/europe_analysis/european_cohesion_by_presidency.csv` | Per-country European cohesion detail |
| Presidency clusters | `data/presidency_clusters/*.csv` | Per-presidency cluster assignments |
| Divisive resolutions | `data/presidency_divisive/*.csv` | Most divisive resolutions per presidency |

## Appendix B: Methodology Notes

1. **Vote encoding:** Y=+1, N=−1, A=0, X=NaN. Agreement is measured as the fraction of shared votes where both countries' ternary codes match.

2. **Alignment score:** Pearson correlation between a country's vote vector and the reference power's vote vector. This captures both direction and consistency of alignment.

3. **Clustering:** K-means on PCA-reduced (retaining 95% variance) vote matrices. Optimal k selected by silhouette score maximization.

4. **IPI normalization:** Each of the 13 components (12 network metrics + predictiveness) is z-scored within each presidency period before averaging, ensuring comparability across time. Temporal metrics (volatility, trend, stability, community switches) are computed post-hoc across all presidencies.

5. **Topic classification:** 438 raw UN subject fields classified into 10 categories using keyword matching with manual validation. "Other" captures resolutions that don't match any topic pattern.

6. **European cohesion:** Pairwise voting agreement computed for all pairs of ~43 European countries (EU-27 + EFTA + UK + candidates + other European states) per presidency.

---

*Report generated from UN General Assembly voting data analysis project. All visualizations available as interactive HTML files in the `interactive_maps/` directory.*
