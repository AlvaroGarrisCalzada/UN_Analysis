# Quantitative Analysis of United Nations General Assembly Voting Patterns (1981-2025): Global Alignment, Bloc Formation, and the Structural Isolation of the United States

**Alvaro Garriscalzada**

February 2026

---

## 1. Introduction

The United Nations General Assembly (UNGA) is the principal deliberative organ of the United Nations system, comprising all 193 member states, each holding one vote. Since 1946, the Assembly has adopted thousands of resolutions on matters ranging from decolonization and nuclear disarmament to human rights, international law, and economic development. Unlike the Security Council, the General Assembly operates without a veto mechanism, making its voting records a uniquely comprehensive dataset for studying the structure of international alignment.

This study examines 947,434 individual vote records across 5,694 resolutions cast by 202 member states from 1981 through 2025, organized around eight United States presidential administrations: Reagan (1981-1988), Bush Sr (1989-1992), Clinton (1993-2000), Bush Jr (2001-2008), Obama (2009-2016), Trump I (2017-2020), Biden (2021-2024), and Trump II (2025-present). The analysis employs correlation-based alignment scoring, K-means clustering on PCA-reduced vote matrices, and topic-level disaggregation to characterize the evolving structure of global voting blocs.

The central research question is whether U.S. isolation in the General Assembly is a function of individual presidential foreign policy choices or a structural feature of the institution itself. The answer, as the data demonstrates, is primarily the latter.

## 2. Data and Methods

### 2.1 Data Source

The dataset consists of all recorded roll-call votes in the United Nations General Assembly obtained from the UN Digital Library (digitallibrary.un.org), snapshot dated 2026-02-06. Each observation is a (country, resolution) pair with the associated vote. The dataset contains 947,434 records, 5,694 unique resolutions, and 202 unique country codes, including historical entities (DDR, CSK, SUN, YUG, YMD, EAT, EAZ).

### 2.2 Vote Encoding

Votes are encoded in a ternary scheme: Yes = +1, No = -1, Abstain = 0, and Absent/Non-voting = NaN. This encoding is preferred over binary alternatives because it preserves the information content of strategic abstentions, which are a common diplomatic tool in the General Assembly. The superiority of ternary encoding was validated empirically: clustering on ternary-encoded data yielded a silhouette score of 0.44 compared to 0.30 for binary encoding.

The vote distribution across the full dataset is heavily skewed toward affirmative votes: Yes accounts for 75.1% of all votes cast, Abstain for 10.7%, Non-voting for 9.3%, and No for only 5.0%. This structural dominance of Yes votes is a defining feature of the UNGA. Most resolutions pass with large majorities, making the minority No and Abstain positions analytically significant as markers of dissent.

### 2.3 Presidential Periods

The dataset is segmented into eight presidential administration periods based on U.S. inauguration dates. Each period contains a different number of resolutions and participating countries, reflecting the growth of UN membership over time and variable General Assembly activity:

| Presidency | Period | Resolutions | Countries |
|---|---|---|---|
| Reagan | 1981-1988 | 1,198 | 158 |
| Bush Sr | 1989-1992 | 352 | 180 |
| Clinton | 1993-2000 | 563 | 188 |
| Bush Jr | 2001-2008 | 627 | 194 |
| Obama | 2009-2016 | 586 | 193 |
| Trump I | 2017-2020 | 401 | 193 |
| Biden | 2021-2024 | 358 | 193 |
| Trump II | 2025-present | 192 | 191 |

### 2.4 Alignment Score

The pro-U.S. alignment score for each country is computed as the Pearson correlation coefficient between that country's ternary vote vector and the United States vote vector across all resolutions within each presidency. Pearson correlation is selected over cosine similarity because it is more interpretable (ranging from -1 for perfect opposition to +1 for perfect alignment) and accounts for the mean-centering of vote patterns. The overall alignment score is the arithmetic mean across all presidencies where both countries voted.

### 2.5 Clustering

K-means clustering is applied to country-vote matrices that have been reduced to their principal components (retaining 95% of variance). The optimal number of clusters (k) for each presidency period is selected by maximizing the silhouette score across a range of k values. Silhouette scores measure cluster separation quality on a scale from 0 (random assignment) to 1 (perfect separation).

### 2.6 Topic Classification

The 5,694 resolutions are classified into ten substantive categories using keyword matching on 438 raw UN subject fields: Nuclear and Disarmament (1,100 resolutions), Palestine and Middle East (829), Human Rights (813), Decolonization and Sovereignty (358), International Law and UN Reform (291), Economic Development (158), Specific Country Situations (135), Health and Humanitarian (44), Terrorism and Security (34), Environment and Climate (17), and Other (2,441). The classification was validated manually for accuracy.

### 2.7 Cluster Switching

Cluster switching rates quantify the percentage of countries that change their K-means cluster assignment at each presidential transition. This metric captures the degree of global realignment induced by changes in U.S. leadership.

## 3. Results

### 3.1 Global Alignment with the United States

The trajectory of the global pro-U.S. mean reveals the cyclical nature of American diplomatic standing in the General Assembly:

| Presidency | Pro-US Mean | Characterization |
|---|---|---|
| Bush Sr | +0.031 | Post-Cold War peak (highest recorded) |
| Clinton | +0.007 | Moderate alignment |
| Reagan | -0.033 | Cold War baseline |
| Biden | -0.012 | Partial recovery |
| Obama | -0.057 | Moderate isolation |
| Trump I | -0.077 | Deepening isolation |
| Bush Jr | -0.111 | Post-Iraq War isolation |
| Trump II | -0.171 | Deepest isolation (lowest recorded) |

The post-Cold War period under Bush Sr represents the only presidency where the global mean alignment with the United States is positive. Every subsequent administration has experienced negative mean alignment, with Trump II recording the lowest value in the dataset at -0.171.

### 3.2 Countries Most Aligned with the United States

The fifteen countries most aligned with the United States across the full study period are: Israel (+0.713), Germany/pre-unification (+0.623), Micronesia (+0.588), Canada (+0.542), United Kingdom (+0.533), Marshall Islands (+0.494), Australia (+0.487), Palau (+0.478), Luxembourg (+0.474), Italy (+0.473), Belgium (+0.461), Japan (+0.446), Iceland (+0.440), France (+0.437), and Denmark (+0.431).

This coalition is composed primarily of Western European NATO allies, Anglophone nations, and Pacific Island states. Israel is the most aligned country by a substantial margin, with an alignment score 22% higher than the second-place country. Only Israel maintains a majority agreement rate with the United States (75.6%). Major Western allies including the United Kingdom (51.9%), France (45.1%), and Australia (39.4%) disagree with the United States on roughly half to two-thirds of all resolutions.

### 3.3 Countries Most Opposed to the United States

The fifteen most opposed countries are: North Korea (-0.612), Cuba (-0.506), Syria (-0.501), Vietnam (-0.474), Namibia (-0.434), Algeria (-0.440), Angola (-0.414), Soviet Union (-0.407), Belarus (-0.380), Libya (-0.379), Mozambique (-0.375), Laos (-0.369), East Germany (-0.366), South Yemen (-0.373), and Eritrea (-0.396).

This bloc comprises communist and socialist states, former Soviet allies, and post-colonial states with contentious relations with the West. Many are located in Africa and the Middle East.

### 3.4 Superpower Bloc Comparison

A comparative analysis of the three superpower voting blocs reveals a stark asymmetry:

China commands the broadest and deepest alignment network. Its top ten aligned countries (North Korea, Pakistan, Iran, Zimbabwe, Cuba, Syria, Sudan, Vietnam, Laos, Brunei) all maintain agreement rates above 86%. Approximately 170 countries agree with China on more than 50% of resolutions, and approximately 90 countries exceed 80% agreement.

Russia's sphere of influence is narrower and more geographically concentrated, anchored by Belarus (76.8% agreement) and the Central Asian republics (Tajikistan, Kyrgyzstan, Uzbekistan, Kazakhstan at 68-73%). Approximately 120 countries agree with Russia more than 50% of the time, but only about 5 exceed 80%.

The United States has the smallest alignment network. Only approximately 15 countries agree with it more than 50% of the time, only Israel exceeds 70%, and no country exceeds 80% agreement.

This asymmetry is the defining structural feature of the UNGA: China votes with the majority on most issues, giving it a naturally high agreement rate with the developing world. The United States frequently votes in a small minority.

### 3.5 Topic-Level Alignment

The disaggregation of voting patterns by substantive topic reveals that the subject matter of resolutions is the single strongest predictor of alignment patterns:

| Topic | USA Agreement | China Agreement | Russia Agreement |
|---|---|---|---|
| Decolonization and Sovereignty | 5.0% | 87.8% | 76.0% |
| Palestine and Middle East | 6.6% | 84.7% | 75.3% |
| Economic Development | 14.6% | 79.1% | 74.1% |
| Human Rights | 20.4% | 69.2% | 58.2% |
| International Law and UN Reform | 20.4% | 82.7% | 67.6% |
| Environment and Climate | 22.2% | 90.5% | 90.5% |
| Health and Humanitarian | 24.7% | 70.5% | 62.4% |
| Nuclear and Disarmament | 27.4% | 65.2% | 53.5% |
| Specific Country Situations | 37.7% | 45.7% | 37.1% |
| Terrorism and Security | 51.6% | 61.9% | 57.8% |

China has the highest global agreement rate on every single topic category. The United States achieves majority alignment only on Terrorism and Security (51.6%), a category comprising only 34 resolutions. On Palestine and Decolonization, the United States is extraordinarily isolated with fewer than 7% of countries agreeing with its positions.

The topic-level analysis across presidencies reveals further patterns. On Palestine, the U.S. agreement rate declined from 11.4% under Reagan to as low as 3.7% under Obama. On Nuclear and Disarmament, multilateral administrations (Clinton at 39.7%, Biden at 41.4%) achieved markedly higher alignment than unilateral ones (Trump II at 19.5%). Specific Country Situations is the only topic where the United States approaches or exceeds majority alignment, particularly under Trump I (49.7%) and Biden (45.5%), driven by Western-led coalitions targeting Myanmar, North Korea, Iran, and Syria.

### 3.6 Cluster Dynamics and Realignment

The overall cluster structure of the UNGA reveals a primary division into two major blocs. Cluster 7, comprising approximately 130 countries from the Global South, Non-Aligned Movement, and developing world, constitutes the anti-U.S. majority. Cluster 5, comprising approximately 40 Western European, NATO, and developed democratic states, constitutes the pro-U.S. minority. Smaller clusters include the ultra-pro-U.S. Pacific Islands (Micronesia, Marshall Islands, Palau), the U.S.-Israel dyad, and historical entities (Soviet bloc states).

Cluster switching rates at presidential transitions reveal the degree of global realignment:

| Transition | Switch Rate | Interpretation |
|---|---|---|
| Reagan to Bush Sr | 96.8% | Post-Cold War realignment |
| Bush Sr to Clinton | 29.3% | Post-Cold War stability (lowest) |
| Clinton to Bush Jr | 96.8% | Iraq War polarization |
| Bush Jr to Obama | 93.2% | Significant reshuffling |
| Obama to Trump I | 64.8% | Moderate realignment |
| Trump I to Biden | 92.7% | Multilateral return |
| Biden to Trump II | 97.4% | Near-total realignment (highest) |

The Bush Sr to Clinton transition is the most stable (29.3%), reflecting the consolidated post-Cold War liberal order. The Biden to Trump II transition shows the highest instability (97.4%), with 186 of 191 countries changing cluster. The number of distinct voting clusters under Trump II increased from the typical 4 to 9, indicating extreme fragmentation of the global order.

## 4. Discussion

### 4.1 The Structural Nature of U.S. Isolation

The most robust finding of this analysis is that U.S. isolation in the UNGA is structural rather than attributable to any individual administration. The pro-U.S. mean has never risen above +0.031 and has been negative for six of eight presidencies. The United States achieves majority agreement on only one topic category, and even on that topic, China's agreement rate is higher. This isolation is a consequence of the UNGA's one-country-one-vote system, which amplifies the voice of the 130+ developing nations that consistently align with China and Russia on decolonization, Palestinian rights, disarmament, and economic development.

### 4.2 China as the Consensus Power

China emerges from this analysis as the dominant consensus power in the General Assembly. Its voting positions align with the global majority on every substantive topic. With agreement rates of 84-91% on Palestine, Decolonization, Environment, and International Law, China has positioned itself as the institutional voice of the Global South. Its high agreement rates extend well beyond its ideological allies (North Korea, Cuba, Zimbabwe) to encompass non-aligned states across Africa, Asia, and Latin America.

### 4.3 The Presidential Effect

While U.S. isolation is structural, the magnitude varies measurably with presidential administrations. Multilateral administrations (Bush Sr, Clinton, Biden) partially recover U.S. standing, while unilateral or hawkish administrations (Bush Jr, Trump I, Trump II) deepen isolation. The Biden to Trump II transition produced the largest global realignment in the dataset, with 97.4% of countries changing cluster and the number of distinct clusters nearly doubling from 4 to 9.

### 4.4 Topic Sensitivity

The subject matter of resolutions is the strongest predictor of alignment patterns, more powerful than presidential period or regional identity. On Palestine and Decolonization, the United States is nearly universally isolated regardless of administration. On Specific Country Situations and Terrorism, the United States approaches or achieves majority alignment. This suggests that the composition of the UNGA agenda, heavily weighted toward issues where the U.S. is structurally in the minority, is a primary driver of measured isolation.

## 5. Limitations

Several limitations must be acknowledged. Abstentions may signal strategic neutrality rather than indifference, and the ternary encoding treats them as intermediate positions, which may not capture all diplomatic nuance. The UNGA agenda does not represent all global issues; resolution topics reflect UN institutional priorities. Absent votes (9.3% of the dataset) may be non-random, as smaller states with fewer UN mission resources miss sessions more frequently. The topic classification relies on keyword matching rather than manual expert coding, and the residual "Other" category (2,441 resolutions) is substantial. Finally, the Trump II period is based on only 192 resolutions, a smaller sample than other presidencies.

## 6. Conclusion

This analysis of 947,434 United Nations General Assembly votes across eight U.S. presidential administrations demonstrates that the United States occupies a structurally peripheral position in the world's most universal deliberative body. This isolation is persistent across administrations, pervasive across topic categories, and rooted in the institutional architecture of the General Assembly rather than in any single foreign policy choice. China, by contrast, has positioned itself as the consensus power of the Assembly, aligning with the global majority on every substantive category. Presidential transitions create measurable disruptions in global voting patterns, with the Biden to Trump II transition producing the most extensive realignment in four decades. The data suggest that the question is not whether the United States is isolated in the UNGA, as the evidence is unambiguous, but whether this structural isolation carries consequences for the multilateral order.

## References

1. United Nations Digital Library. General Assembly Voting Records. https://digitallibrary.un.org/
2. Voeten, E. (2013). Data and Analyses of Voting in the United Nations General Assembly. Routledge Handbook of International Organization.
3. Bailey, M. A., Strezhnev, A., and Voeten, E. (2017). Estimating Dynamic State Preferences from United Nations Voting Data. Journal of Conflict Resolution, 61(2), 430-456.
4. Burt, R. S. (1992). Structural Holes: The Social Structure of Competition. Harvard University Press.
5. Newman, M. E. J. (2004). Fast Algorithm for Detecting Community Structure in Networks. Physical Review E, 69(6).
6. Blondel, V. D., Guillaume, J.-L., Lambiotte, R., and Lefebvre, E. (2008). Fast Unfolding of Communities in Large Networks. Journal of Statistical Mechanics, P10008.

---

*Data, code, and interactive visualizations are available in the accompanying repository.*
