"""
Generate LinkedIn-optimized graphs for the Trump II isolation story.
Focused, clean, high-impact visualizations with annotations.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

OUT = '/Users/alvarogarriscalzada/Desktop/Quant Analysis/UN/linkedin_post'
os.makedirs(OUT, exist_ok=True)

# ── Load data ──
ipi = pd.read_csv('data/influence/influence_power_index_presidency.csv')
summary = pd.read_csv('data/global_analysis/presidency_summary_metrics.csv')
topic = pd.read_csv('data/global_analysis/topic_summary_by_presidency.csv')
temp = pd.read_csv('data/influence/temporal_network_metrics.csv')

PRES_ORDER = ['Reagan', 'Bush_Sr', 'Clinton', 'Bush_Jr', 'Obama', 'Trump_I', 'Biden', 'Trump_II']
PRES_LABELS = ['Reagan\n1981-88', 'Bush Sr\n1989-92', 'Clinton\n1993-00', 'Bush Jr\n2001-08', 
               'Obama\n2009-16', 'Trump I\n2017-20', 'Biden\n2021-24', 'Trump II\n2025-']
PRES_COLORS = ['#2166ac', '#67a9cf', '#d1e5f0', '#b2182b', '#d6604d', '#f4a582', '#92c5de', '#b2182b']
# Red for Republicans, Blue for Democrats
PARTY_COLORS = ['#b2182b', '#b2182b', '#2166ac', '#b2182b', '#2166ac', '#b2182b', '#2166ac', '#b2182b']

plt.rcParams.update({
    'font.size': 13,
    'font.family': 'sans-serif',
    'axes.titlesize': 16,
    'axes.titleweight': 'bold',
    'figure.facecolor': 'white',
    'axes.facecolor': '#fafafa',
    'axes.grid': True,
    'grid.alpha': 0.3,
})

# ═══════════════════════════════════════════════════════════════════════
# GRAPH 1: USA Isolation Score Across Presidencies (pro_us_mean)
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 6.5))

pro_us = summary.set_index('presidency').loc[PRES_ORDER, 'pro_us_mean'].values

bars = ax.bar(range(8), pro_us, color=PARTY_COLORS, edgecolor='white', linewidth=1.5, width=0.65, zorder=3)
ax.axhline(0, color='black', linewidth=1, zorder=2)

for i, (val, label) in enumerate(zip(pro_us, PRES_LABELS)):
    ax.text(i, val + (0.008 if val >= 0 else -0.015), f'{val:+.3f}', ha='center', va='bottom' if val >= 0 else 'top', 
            fontsize=11, fontweight='bold', color='white' if abs(val) > 0.05 else 'black',
            bbox=dict(boxstyle='round,pad=0.2', facecolor=PARTY_COLORS[i], alpha=0.9, edgecolor='none'))

ax.set_xticks(range(8))
ax.set_xticklabels(PRES_LABELS, fontsize=10)
ax.set_ylabel('Global Alignment Score\n(positive = world agrees with US)', fontsize=12)
ax.set_title('U.S. Global Alignment in the UN General Assembly\nTrump II Reaches the Deepest Isolation in 40 Years', fontsize=15, pad=15)

# Add annotation arrow to Trump II
ax.annotate('DEEPEST ISOLATION\nin the dataset', xy=(7, pro_us[7]), xytext=(5.5, pro_us[7]-0.07),
            arrowprops=dict(arrowstyle='->', color='#b2182b', lw=2),
            fontsize=12, fontweight='bold', color='#b2182b', ha='center')

# Legend
rep_patch = mpatches.Patch(color='#b2182b', label='Republican')
dem_patch = mpatches.Patch(color='#2166ac', label='Democrat')
ax.legend(handles=[rep_patch, dem_patch], loc='upper right', fontsize=11, framealpha=0.9)

ax.set_ylim(min(pro_us)-0.12, max(pro_us)+0.06)
fig.text(0.5, 0.01, 'Data: 947,434 vote records from UN Digital Library (1981–2025) | Analysis: Network Science (12-metric IPI model)', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/01_us_isolation_by_presidency.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 1: US Isolation by Presidency")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 2: USA IPI Rank (always at the bottom)
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 6.5))

usa_data = []
for p in PRES_ORDER:
    sub = ipi[ipi['presidency'] == p].sort_values('IPI', ascending=False).reset_index(drop=True)
    usa_row = sub[sub['country'] == 'USA']
    if not usa_row.empty:
        rank = usa_row.index[0] + 1
        total = len(sub)
        usa_data.append({'pres': p, 'rank': rank, 'total': total, 'pct': rank/total*100, 'ipi': usa_row['IPI'].values[0]})

df_usa = pd.DataFrame(usa_data)

# Plot as percentile (bottom %)
pct_bottom = [(d['total'] - d['rank'] + 1) / d['total'] * 100 for d in usa_data]
ax.fill_between(range(8), 0, pct_bottom, alpha=0.15, color='#b2182b', zorder=2)
ax.plot(range(8), pct_bottom, 'o-', color='#b2182b', markersize=10, linewidth=2.5, zorder=3, markerfacecolor='white', markeredgewidth=2.5)

for i, d in enumerate(usa_data):
    ax.text(i, pct_bottom[i]+1.2, f"#{d['rank']}/{d['total']}", ha='center', va='bottom', fontsize=10, fontweight='bold')

ax.set_xticks(range(8))
ax.set_xticklabels(PRES_LABELS, fontsize=10)
ax.set_ylabel('USA Percentile (from bottom)', fontsize=12)
ax.set_title('Where Does the USA Rank in Global Influence?\n12-Metric Network Analysis of UNGA Voting', fontsize=15, pad=15)
ax.set_ylim(0, 15)
ax.axhline(1, color='gray', linestyle='--', alpha=0.5, label='Dead last (1st percentile)')
ax.legend(fontsize=10)

fig.text(0.5, 0.01, 'Influence Power Index: degree, betweenness, closeness, eigenvector, PageRank, brokerage, core-periphery, k-shell, multiplex, flow, gravity, bloc leadership, predictiveness', 
         ha='center', fontsize=8, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/02_usa_rank_bottom.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 2: USA Rank (bottom)")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 3: Topic-based isolation heatmap for Trump II
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(14, 7))

topics_order = [
    'Decolonization & Sovereignty',
    'Palestine & Middle East', 
    'Economic Development',
    'International Law & UN Reform',
    'Health & Humanitarian',
    'Human Rights',
    'Nuclear & Disarmament',
    'Specific Country Situations'
]

topic_short = {
    'Decolonization & Sovereignty': 'Decolonization',
    'Palestine & Middle East': 'Palestine',
    'Economic Development': 'Econ. Development',
    'International Law & UN Reform': 'Intl Law & UN',
    'Health & Humanitarian': 'Health & Humanitarian',
    'Human Rights': 'Human Rights',
    'Nuclear & Disarmament': 'Nuclear & Disarm.',
    'Specific Country Situations': 'Country Situations'
}

# Build matrix: topic x presidency
matrix_us = []
matrix_cn = []
topics_used = []
for t in topics_order:
    row_us = []
    row_cn = []
    for p in PRES_ORDER:
        val = topic[(topic['topic'] == t) & (topic['presidency'] == p)]
        if not val.empty:
            row_us.append(val['avg_agree_us'].values[0])
            row_cn.append(val['avg_agree_cn'].values[0])
        else:
            row_us.append(np.nan)
            row_cn.append(np.nan)
    matrix_us.append(row_us)
    matrix_cn.append(row_cn)
    topics_used.append(topic_short.get(t, t))

matrix_us = np.array(matrix_us)

im = ax.imshow(matrix_us, cmap='RdYlGn', aspect='auto', vmin=0, vmax=0.7)

for i in range(len(topics_used)):
    for j in range(8):
        val = matrix_us[i, j]
        if not np.isnan(val):
            color = 'white' if val < 0.15 or val > 0.55 else 'black'
            ax.text(j, i, f'{val:.1%}', ha='center', va='center', fontsize=10, fontweight='bold', color=color)

ax.set_xticks(range(8))
ax.set_xticklabels(PRES_LABELS, fontsize=9)
ax.set_yticks(range(len(topics_used)))
ax.set_yticklabels(topics_used, fontsize=11)

# Highlight Trump II column
rect = plt.Rectangle((6.5, -0.5), 1, len(topics_used), linewidth=3, edgecolor='#b2182b', facecolor='none', zorder=4)
ax.add_patch(rect)
ax.text(7, -0.85, '▼ TRUMP II', ha='center', fontsize=11, fontweight='bold', color='#b2182b')

plt.colorbar(im, ax=ax, label='Global Agreement with US Position', shrink=0.8)
ax.set_title('How Much Does the World Agree with the US? (by Topic & Presidency)\nGreen = High Agreement | Red = Near-Total Isolation', fontsize=14, pad=15)

fig.text(0.5, 0.01, 'Data: 5,694 UNGA resolutions classified into 10 topic categories | Cell values = % of countries voting with the US', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/03_topic_isolation_heatmap.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 3: Topic Isolation Heatmap")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 4: Bloc sizes — USA vs China vs Russia aligned countries
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 6.5))

n_us = []
n_cn = []
n_ru = []
for p in PRES_ORDER:
    sub = topic[topic['presidency'] == p]
    n_us.append(sub['n_us_aligned'].mean())
    n_cn.append(sub['n_cn_aligned'].mean())
    n_ru.append(sub['n_ru_aligned'].mean())

x = np.arange(8)
w = 0.25
ax.bar(x - w, n_us, w, color='#2166ac', label='USA-aligned', zorder=3, edgecolor='white')
ax.bar(x, n_cn, w, color='#d6604d', label='China-aligned', zorder=3, edgecolor='white')
ax.bar(x + w, n_ru, w, color='#878787', label='Russia-aligned', zorder=3, edgecolor='white')

for i in range(8):
    ax.text(i - w, n_us[i] + 2, f'{n_us[i]:.0f}', ha='center', fontsize=8, fontweight='bold', color='#2166ac')
    ax.text(i, n_cn[i] + 2, f'{n_cn[i]:.0f}', ha='center', fontsize=8, fontweight='bold', color='#d6604d')

ax.set_xticks(x)
ax.set_xticklabels(PRES_LABELS, fontsize=10)
ax.set_ylabel('Average Countries Aligned (across topics)', fontsize=12)
ax.set_title('Superpower Bloc Sizes in the UNGA\nUSA Has the Smallest Coalition — Shrinking Under Trump II', fontsize=15, pad=15)
ax.legend(fontsize=11, loc='upper right')

# Annotation
ax.annotate('~16 countries\naligned with US\non average', xy=(7 - w, n_us[7]), xytext=(5.2, n_us[7]+40),
            arrowprops=dict(arrowstyle='->', color='#2166ac', lw=1.5),
            fontsize=10, color='#2166ac', fontweight='bold', ha='center')

fig.text(0.5, 0.01, 'Alignment defined as: majority of votes matching the reference power per topic per presidency', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/04_bloc_sizes.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 4: Bloc Sizes")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 5: Cluster switching (disruption at transitions)
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 6.5))

switching = pd.read_csv('data/global_analysis/cluster_switching_rates.csv')
rates = switching['switch_rate'].values * 100

transition_labels = ['Reagan→\nBush Sr', 'Bush Sr→\nClinton', 'Clinton→\nBush Jr', 'Bush Jr→\nObamar', 
                     'Obama→\nTrump I', 'Trump I→\nBiden', 'Biden→\nTrump II']

colors_trans = []
for t in switching['transition']:
    if 'Trump_II' in t:
        colors_trans.append('#b2182b')
    elif 'Trump_I' in t and 'Biden' not in t:
        colors_trans.append('#f4a582')
    else:
        colors_trans.append('#4393c3')

bars = ax.bar(range(7), rates, color=colors_trans, edgecolor='white', linewidth=1.5, width=0.6, zorder=3)

for i, val in enumerate(rates):
    ax.text(i, val + 1.5, f'{val:.1f}%', ha='center', fontsize=11, fontweight='bold')

ax.set_xticks(range(7))
ax.set_xticklabels(transition_labels, fontsize=10)
ax.set_ylabel('% of Countries Switching Cluster', fontsize=12)
ax.set_title('Global Realignment at Presidential Transitions\nBiden → Trump II = Highest Disruption in 40 Years (97.4%)', fontsize=15, pad=15)
ax.set_ylim(0, 115)

# Highlight
ax.annotate('97.4% of countries\nchanged voting cluster', xy=(6, rates[6]), xytext=(4.3, 105),
            arrowprops=dict(arrowstyle='->', color='#b2182b', lw=2),
            fontsize=12, fontweight='bold', color='#b2182b', ha='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#fee0d2', edgecolor='#b2182b', alpha=0.9))

fig.text(0.5, 0.01, 'Cluster switching rate: % of countries whose K-means voting cluster changed between consecutive presidencies', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/05_cluster_switching.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 5: Cluster Switching")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 6: Trump II vs Biden — Topic comparison (paired bars)
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 7))

topics_plot = topics_order.copy()
biden_vals = []
trump2_vals = []

for t in topics_plot:
    b = topic[(topic['topic'] == t) & (topic['presidency'] == 'Biden')]
    t2 = topic[(topic['topic'] == t) & (topic['presidency'] == 'Trump_II')]
    biden_vals.append(b['avg_agree_us'].values[0] * 100 if not b.empty else 0)
    trump2_vals.append(t2['avg_agree_us'].values[0] * 100 if not t2.empty else 0)

y = np.arange(len(topics_plot))
h = 0.35
ax.barh(y + h/2, biden_vals, h, color='#2166ac', label='Biden (2021-24)', zorder=3, edgecolor='white')
ax.barh(y - h/2, trump2_vals, h, color='#b2182b', label='Trump II (2025-)', zorder=3, edgecolor='white')

for i in range(len(topics_plot)):
    ax.text(biden_vals[i] + 0.8, y[i] + h/2, f'{biden_vals[i]:.1f}%', va='center', fontsize=10, color='#2166ac', fontweight='bold')
    ax.text(trump2_vals[i] + 0.8, y[i] - h/2, f'{trump2_vals[i]:.1f}%', va='center', fontsize=10, color='#b2182b', fontweight='bold')
    # Delta
    delta = trump2_vals[i] - biden_vals[i]
    marker = '▼' if delta < 0 else '▲'
    color = '#b2182b' if delta < 0 else '#2ca02c'
    ax.text(max(biden_vals[i], trump2_vals[i]) + 8, y[i], f'{marker} {abs(delta):.1f}pp', va='center', fontsize=9, color=color, fontweight='bold')

ax.set_yticks(y)
ax.set_yticklabels([topic_short.get(t, t) for t in topics_plot], fontsize=11)
ax.set_xlabel('Global Agreement with US Position (%)', fontsize=12)
ax.set_title('Biden → Trump II: Topic-by-Topic Collapse\nUS Agreement Drops on Every Major Issue', fontsize=15, pad=15)
ax.legend(fontsize=12, loc='lower right')
ax.set_xlim(0, 65)

fig.text(0.5, 0.01, 'Agreement = % of UN member states voting the same way as the US on resolutions in each topic category', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/06_biden_vs_trump2_topics.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 6: Biden vs Trump II Topics")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 7: USA + Israel IPI trajectory (the "isolation twins")
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 6.5))

for country, color, label in [('USA', '#2166ac', 'United States'), ('ISR', '#b2182b', 'Israel'), 
                                ('GBR', '#4dac26', 'United Kingdom'), ('CHN', '#d6604d', 'China')]:
    vals = []
    for p in PRES_ORDER:
        row = ipi[(ipi['country'] == country) & (ipi['presidency'] == p)]
        vals.append(row['IPI'].values[0] if not row.empty else np.nan)
    
    lw = 3 if country in ['USA', 'ISR'] else 1.5
    alpha = 1 if country in ['USA', 'ISR'] else 0.6
    ax.plot(range(8), vals, 'o-', color=color, label=label, linewidth=lw, markersize=8 if country in ['USA', 'ISR'] else 5, alpha=alpha, zorder=4 if country in ['USA', 'ISR'] else 2)

ax.axhline(0, color='gray', linestyle='--', alpha=0.5, linewidth=1)
ax.fill_between(range(8), -2, 0, alpha=0.05, color='red')
ax.text(3.5, -1.9, 'NEGATIVE INFLUENCE ZONE', ha='center', fontsize=10, color='#b2182b', alpha=0.5, fontstyle='italic')

ax.set_xticks(range(8))
ax.set_xticklabels(PRES_LABELS, fontsize=10)
ax.set_ylabel('Influence Power Index (IPI)', fontsize=12)
ax.set_title('The Isolation Twins: USA & Israel vs the World\n40 Years of Negative Influence in the UN General Assembly', fontsize=15, pad=15)
ax.legend(fontsize=11, loc='upper right')

fig.text(0.5, 0.01, 'IPI = composite of 12 network science metrics measuring structural influence in the UNGA voting network', 
         ha='center', fontsize=9, color='gray')
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(f'{OUT}/07_isolation_twins.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 7: Isolation Twins")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 8: Key numbers summary card
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(12, 8))
ax.axis('off')

# Title
ax.text(0.5, 0.95, 'TRUMP II & THE UNITED NATIONS: BY THE NUMBERS', ha='center', va='top',
        fontsize=20, fontweight='bold', color='#1a1a2e', transform=ax.transAxes)
ax.text(0.5, 0.90, 'Quantitative Analysis of 947,434 UNGA Vote Records (1981-2025)', ha='center', va='top',
        fontsize=12, color='gray', transform=ax.transAxes)

stats = [
    ('−0.171', 'Global Alignment Score', 'Lowest of any presidency in 40 years'),
    ('#187/191', 'USA Influence Ranking', 'Bottom 2% of all countries'),
    ('97.4%', 'Cluster Switching Rate', 'Highest disruption at any transition'),
    ('0.7%', 'Agreement on Decolonization', 'Only 3 countries side with the US'),
    ('5.0%', 'Agreement on Palestine', 'Only 12 countries side with the US'),
    ('$4.6 bn', 'Unpaid UN Dues', 'UN faces "imminent financial collapse"'),
    ('9', 'Voting Clusters Detected', 'vs 4 under most other presidencies'),
    ('186/191', 'Countries Realigned', 'The most disruptive transition ever'),
]

for i, (num, title, desc) in enumerate(stats):
    row = i // 2
    col = i % 2
    x = 0.05 + col * 0.5
    y = 0.78 - row * 0.17
    
    # Background box
    rect = plt.Rectangle((x-0.02, y-0.06), 0.46, 0.14, transform=ax.transAxes,
                         facecolor='#f0f2f5' if i % 2 == 0 else '#e8eef5', edgecolor='#cccccc', linewidth=0.5, zorder=1)
    ax.add_patch(rect)
    
    ax.text(x + 0.02, y + 0.04, num, fontsize=22, fontweight='bold', color='#b2182b', transform=ax.transAxes, va='center')
    ax.text(x + 0.18, y + 0.04, title, fontsize=12, fontweight='bold', color='#1a1a2e', transform=ax.transAxes, va='center')
    ax.text(x + 0.18, y - 0.02, desc, fontsize=10, color='#666666', transform=ax.transAxes, va='center')

fig.text(0.5, 0.02, 'Data sources: UN Digital Library + Reuters + Al Jazeera | Analysis: 12-metric network science model', 
         ha='center', fontsize=9, color='gray')
plt.savefig(f'{OUT}/08_key_numbers.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 8: Key Numbers Summary")


# ═══════════════════════════════════════════════════════════════════════
# GRAPH 9: News confirmation timeline
# ═══════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(13, 5.5))
ax.axis('off')

ax.text(0.5, 0.97, 'DATA MEETS HEADLINES: Our Analysis Confirmed by Real Events', ha='center', va='top',
        fontsize=17, fontweight='bold', color='#1a1a2e', transform=ax.transAxes)

events = [
    ('Jan 2025', 'US withdraws from WHO, Paris\nAgreement, UN Human Rights Council', 'Our data: US agreement on\nHealth topics = 1.3%'),
    ('Jan 2026', 'Trump launches "Board of Peace"\nas alternative to UN system', 'Our data: 97.4% cluster\nrealignment at transition'),
    ('Jan 2026', 'UN warns of "imminent financial\ncollapse" — US owes $4.6bn', 'Our data: US isolation\nscore = −0.171 (record low)'),
    ('Feb 2026', 'US pressures Vanuatu to drop\nICJ climate resolution at UNGA', 'Our data: US agreement on\nclimate/environment = 1.3%'),
    ('Feb 2026', 'Italy refuses to join "Board of\nPeace" — France, UK, Germany too', 'Our data: 9 voting clusters\ndetected (fragmentation)'),
]

for i, (date, headline, data_point) in enumerate(events):
    y = 0.82 - i * 0.16
    
    # Date
    ax.text(0.02, y, date, fontsize=10, fontweight='bold', color='white', transform=ax.transAxes, va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#2166ac', edgecolor='none'))
    
    # Headline
    ax.text(0.14, y, headline, fontsize=10, color='#1a1a2e', transform=ax.transAxes, va='center')
    
    # Arrow
    ax.text(0.55, y, '→', fontsize=16, color='#b2182b', transform=ax.transAxes, va='center', fontweight='bold')
    
    # Data point
    ax.text(0.60, y, data_point, fontsize=10, color='#b2182b', fontweight='bold', transform=ax.transAxes, va='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#fee0d2', edgecolor='#b2182b', alpha=0.7))

fig.text(0.5, 0.02, 'Headlines: Reuters, Al Jazeera (Jan-Feb 2026) | Data: Quantitative UNGA voting analysis using NetworkX + 12-metric IPI', 
         ha='center', fontsize=9, color='gray')
plt.savefig(f'{OUT}/09_news_vs_data.png', dpi=200, bbox_inches='tight')
plt.close()
print("✓ Graph 9: News vs Data")


print(f"\n✅ All graphs saved to: {OUT}/")
print(f"   Total files: {len(os.listdir(OUT))}")
