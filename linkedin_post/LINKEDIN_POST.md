# LinkedIn Post — Trump II & U.S. Isolation at the UN

> **Usage notes:** This is a long-form LinkedIn article/post. You can use it as a full article or extract sections for shorter posts. The suggested carousel images are numbered in the `linkedin_post/` folder. Recommended: post as an article with 5-8 images, or split into a multi-post series.

---

## POST (English version)

---

**📊 I analyzed 947,434 UN General Assembly votes using network science. The results are stunning.**

I built a 12-metric Influence Power Index using graph theory and network analysis on nearly 1 million voting records from the UN Digital Library (1981–2025), spanning 5,694 resolutions and 202 member states across 8 U.S. presidencies.

Here's what the data says about Trump II and U.S. isolation — and how the headlines are confirming it in real time.

---

**🔴 FINDING #1: Trump II marks the deepest U.S. isolation in 40 years.**

The global alignment score — how much the world agrees with the U.S. in the General Assembly — has dropped to −0.171 under Trump II. That's the lowest value of any presidency in the dataset.

For context:
→ Bush Sr (post-Cold War): +0.031 (highest ever)
→ Biden: −0.012
→ Trump II: −0.171 (lowest ever)

The data doesn't lie: no presidency has pushed the U.S. further from global consensus.

📰 *In the news: UN Secretary-General Guterres warned of "imminent financial collapse" in January 2026 as the U.S. owes $4.6 billion in unpaid dues. The Trump administration announced plans to withdraw from dozens of UN agencies.*

[📸 Image: 01_us_isolation_by_presidency.png]

---

**🔴 FINDING #2: The U.S. ranks in the bottom 2% of global influence — every single presidency.**

Using 12 network science metrics (degree centrality, betweenness, PageRank, eigenvector, brokerage/structural holes, k-core, k-shell, multiplex centrality, current-flow betweenness, global gravity, bloc leadership, and predictiveness), I computed an Influence Power Index for every country in every presidency.

The result? The United States has NEVER escaped the bottom 3 countries.

→ Reagan: #158 out of 158 (dead last)
→ Obama: #193 out of 193 (dead last)
→ Biden: #192 out of 193 (best score: IPI = −0.90)
→ Trump II: #187 out of 191 (IPI = −1.13)

This isn't about any single president. It's structural. The U.S. votes in a small minority on decolonization, Palestine, nuclear disarmament, and development — the issues that dominate the Assembly's agenda.

📰 *In the news: The U.S. pressured Vanuatu in February 2026 to withdraw a UN draft resolution supporting the ICJ's climate change ruling — with only ~3 countries backing the U.S. position on environment/climate issues (agreement rate: 1.3%).*

[📸 Image: 02_usa_rank_bottom.png]

---

**🔴 FINDING #3: On every single topic, Trump II is more isolated than Biden.**

The topic-by-topic breakdown is devastating:

| Topic | Biden | Trump II | Change |
|---|---|---|---|
| Decolonization | 2.2% | 0.7% | ▼ −1.5pp |
| Palestine | 7.2% | 5.0% | ▼ −2.2pp |
| Health & Humanitarian | 5.1% | 1.3% | ▼ −3.8pp |
| Economic Development | 5.3% | 3.6% | ▼ −1.7pp |
| International Law | 10.7% | 7.3% | ▼ −3.4pp |
| Human Rights | 17.3% | 15.7% | ▼ −1.6pp |
| Nuclear & Disarmament | 19.7% | 19.5% | ▼ −0.2pp |
| Country Situations | 40.1% | 37.4% | ▼ −2.7pp |

On decolonization, only 3 countries in the entire UNGA vote with the United States. On Palestine, only 12.

📰 *In the news: Trump withdrew from the WHO, the Paris Climate Agreement, and the UN Human Rights Council in 2025. Our data shows the U.S. agreement rate on health topics collapsed to 1.3%.*

[📸 Images: 03_topic_isolation_heatmap.png + 06_biden_vs_trump2_topics.png]

---

**🔴 FINDING #4: Biden → Trump II triggered the largest global realignment in 40 years.**

When I ran K-means clustering on voting patterns, 97.4% of countries changed their voting cluster at the Biden → Trump II transition. That's 186 out of 191 countries.

For comparison:
→ Bush Sr → Clinton: 29.3% (lowest disruption)
→ Clinton → Bush Jr: 96.8%
→ Biden → Trump II: 97.4% (highest disruption)

And the number of distinct voting clusters jumped from 4 (the norm under every other presidency) to **9** — indicating extreme fragmentation of the global order.

📰 *In the news: Trump launched the "Board of Peace" in Davos as an alternative to the UN system. Italy, France, Germany, and the UK have all refused to join. The UN called it an attempt to "sideline" the institution.*

[📸 Image: 05_cluster_switching.png]

---

**🔴 FINDING #5: The U.S. and Israel are structurally locked as the "isolation twins."**

Across all 8 presidencies, the U.S. and Israel are consistently the two countries with the most negative Influence Power Index. Their IPI trajectories move in parallel — always deep in negative territory while countries like China maintain positive or neutral positions.

This isn't about politics. It's about network topology: the U.S. and Israel vote so far from the global center that they cannot:
- Predict outcomes (low predictiveness)
- Bridge between communities (low brokerage)
- Connect to well-connected countries (low eigenvector centrality)

📰 *In the news: Arab and Muslim nations condemned Israel's annexation plan at the UN in February 2026. The U.S. agreement rate on Palestine stands at 5.0% — meaning 95% of the world votes against the U.S.-Israel position.*

[📸 Image: 07_isolation_twins.png]

---

**📐 THE METHODOLOGY**

This isn't opinion. It's network science applied to the largest available dataset of multilateral voting behavior:

- **Data:** 947,434 individual vote records from the UN Digital Library
- **Period:** 1981–2025 (Reagan through Trump II)
- **Model:** 12-metric Influence Power Index built on NetworkX graph analysis
- **Metrics:** Degree centrality, betweenness, closeness, eigenvector, PageRank, Burt's structural holes (brokerage), k-core, k-shell, greedy modularity communities, multiplex centrality, current-flow betweenness, and temporal stability analysis
- **Clustering:** K-means on PCA-reduced vote matrices with silhouette optimization
- **Topics:** 5,694 resolutions classified into 10 substantive categories

The code, data, and full interactive maps are available for inspection.

[📸 Images: 11_radar_trump2.png + 20_metric_correlation.png]

---

**💡 SO WHAT?**

The data reveals a paradox: the world's most powerful country is also the least influential in the world's most universal deliberative body.

This isn't new — it's structural. But Trump II has accelerated it:
✦ Record-low alignment score (−0.171)
✦ Record-high cluster disruption (97.4%)
✦ Withdrawal from UN agencies + unpaid $4.6 billion in dues
✦ Launch of "Board of Peace" as parallel system

The question isn't whether the U.S. is isolated at the UN. The data makes that clear. The question is whether this matters — or whether the administration has decided the UN itself doesn't matter.

The answer to that question will shape the multilateral order for the next decade.

---

#UnitedNations #DataScience #NetworkAnalysis #Geopolitics #InternationalRelations #UNGA #TrumpAdministration #ForeignPolicy #Multilateralism #GraphTheory #DataVisualization #QuantitativeAnalysis #PoliticalScience

---

## SUGGESTED IMAGE CAROUSEL ORDER

For a LinkedIn article, use these images in this order:

1. **08_key_numbers.png** — Lead with the numbers summary card (hook)
2. **01_us_isolation_by_presidency.png** — The main chart showing decline
3. **06_biden_vs_trump2_topics.png** — Biden vs Trump II comparison
4. **03_topic_isolation_heatmap.png** — Full topic heatmap
5. **05_cluster_switching.png** — Cluster disruption
6. **07_isolation_twins.png** — USA & Israel trajectory
7. **04_bloc_sizes.png** — Superpower bloc comparison
8. **09_news_vs_data.png** — Data meets headlines
9. **11_radar_trump2.png** — Network metrics radar (methodology credibility)

For a shorter carousel post (5 images max):
1. **08_key_numbers.png**
2. **01_us_isolation_by_presidency.png**
3. **03_topic_isolation_heatmap.png**
4. **05_cluster_switching.png**
5. **09_news_vs_data.png**

---

## FULL LIST OF IMAGES IN THE FOLDER

| # | File | Description |
|---|---|---|
| 01 | `01_us_isolation_by_presidency.png` | Bar chart: US alignment score per presidency |
| 02 | `02_usa_rank_bottom.png` | Line chart: USA rank (always bottom 2%) |
| 03 | `03_topic_isolation_heatmap.png` | Heatmap: Topic × Presidency agreement rates |
| 04 | `04_bloc_sizes.png` | Bar chart: US vs China vs Russia bloc sizes |
| 05 | `05_cluster_switching.png` | Bar chart: Cluster disruption at transitions |
| 06 | `06_biden_vs_trump2_topics.png` | Paired bars: Biden vs Trump II by topic |
| 07 | `07_isolation_twins.png` | Line chart: USA & Israel IPI trajectories |
| 08 | `08_key_numbers.png` | Summary card with key statistics |
| 09 | `09_news_vs_data.png` | Headlines vs data points alignment |
| 10 | `10_usa_network_heatmap.png` | USA z-score heatmap across all 12 metrics |
| 11 | `11_radar_trump2.png` | Radar chart: 12 metrics for Trump II |
| 12 | `12_radar_biden.png` | Radar chart: 12 metrics for Biden (comparison) |
| 13 | `13_ipi_ranking_evolution.png` | Rank trajectories of 16 key countries |
| 14 | `14_pca_trump2.png` | PCA scatter: Trump II voting clusters |
| 15 | `15_community_kshell_trump2.png` | Community & K-Shell distributions |
| 16 | `16_ipi_trends.png` | IPI time series for 8 major actors |
| 17 | `17_broker_vs_connector_trump2.png` | Structural holes vs eigenvector scatter |
| 18 | `18_pro_us_histogram_trump2.png` | Distribution of pro-US scores |
| 19 | `19_temporal_metrics.png` | Temporal network dynamics 4-panel |
| 20 | `20_metric_correlation.png` | 13×13 correlation matrix of network metrics |

---

## POST (Spanish version — versión en español)

---

**📊 Analicé 947.434 votos de la Asamblea General de la ONU con ciencia de redes. Los resultados son reveladores.**

Construí un Índice de Poder de Influencia de 12 métricas usando teoría de grafos y análisis de redes sobre casi 1 millón de registros de votación de la Biblioteca Digital de la ONU (1981–2025), abarcando 5.694 resoluciones y 202 estados miembros a lo largo de 8 presidencias estadounidenses.

Esto es lo que dicen los datos sobre Trump II y el aislamiento de EE.UU. — y cómo los titulares lo están confirmando en tiempo real.

---

**🔴 HALLAZGO #1: Trump II marca el aislamiento más profundo de EE.UU. en 40 años.**

La puntuación de alineamiento global — cuánto coincide el mundo con EE.UU. en la Asamblea General — ha caído a −0,171 bajo Trump II. Es el valor más bajo de cualquier presidencia en el dataset.

Para contextualizar:
→ Bush Sr (post-Guerra Fría): +0,031 (el más alto)
→ Biden: −0,012
→ Trump II: −0,171 (el más bajo)

📰 *En las noticias: El Secretario General Guterres advirtió de un "colapso financiero inminente" de la ONU en enero de 2026, con EE.UU. debiendo $4.600 millones en cuotas impagadas.*

---

**🔴 HALLAZGO #2: EE.UU. está en el 2% inferior de influencia global — en TODAS las presidencias.**

Usando 12 métricas de ciencia de redes (centralidad de grado, intermediación, PageRank, vector propio, agujeros estructurales de Burt, k-core, k-shell, centralidad multiplex, flujo de corriente, gravedad global, liderazgo de bloque y predictibilidad), calculé un Índice de Poder de Influencia para cada país en cada presidencia.

¿El resultado? Estados Unidos NUNCA ha salido de los 3 últimos países.

→ Reagan: #158/158 (último)
→ Obama: #193/193 (último)
→ Biden: #192/193 (mejor IPI: −0,90)
→ Trump II: #187/191 (IPI: −1,13)

---

**🔴 HALLAZGO #3: En cada tema, Trump II está más aislado que Biden.**

| Tema | Biden | Trump II | Cambio |
|---|---|---|---|
| Descolonización | 2,2% | 0,7% | ▼ −1,5pp |
| Palestina | 7,2% | 5,0% | ▼ −2,2pp |
| Salud | 5,1% | 1,3% | ▼ −3,8pp |
| Desarrollo Económico | 5,3% | 3,6% | ▼ −1,7pp |
| Derecho Internacional | 10,7% | 7,3% | ▼ −3,4pp |
| Derechos Humanos | 17,3% | 15,7% | ▼ −1,6pp |

📰 *En las noticias: EE.UU. presionó a Vanuatu en febrero de 2026 para retirar una resolución sobre el cambio climático. Solo ~3 países apoyan la posición de EE.UU. en temas ambientales (tasa de acuerdo: 1,3%).*

---

**🔴 HALLAZGO #4: La transición Biden → Trump II causó la mayor realineación global en 40 años.**

El 97,4% de los países cambió de clúster de votación — 186 de 191 países. Los clústeres detectados pasaron de 4 (la norma) a 9, indicando una fragmentación extrema del orden global.

📰 *En las noticias: Trump lanzó el "Board of Peace" como alternativa a la ONU. Italia, Francia, Alemania y el Reino Unido se han negado a unirse.*

---

**💡 CONCLUSIÓN**

Los datos revelan una paradoja: el país más poderoso del mundo es también el menos influyente en el órgano deliberativo más universal del planeta.

Esto no es nuevo — es estructural. Pero Trump II lo ha acelerado hasta máximos históricos.

La pregunta no es si EE.UU. está aislado en la ONU. Los datos lo dejan claro. La pregunta es si esto importa — o si la administración ha decidido que la ONU misma no importa.

---

#NacionesUnidas #CienciaDeDatos #AnálisisDeRedes #Geopolítica #RelacionesInternacionales #AGNU #TrumpII #PolíticaExterior #Multilateralismo
