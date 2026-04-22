# ============================================================
#  PROJET — Analyse des Réseaux Sociaux 2026
#  Dataset  : Hamsterster Friendships Network (KONECT)
#  Source   : http://konect.cc/networks/petster-friendships-hamster/
#  Auteur   : [Votre Nom]
# ============================================================

# ── Dépendances ───────────────────────────────────────────────
# pip install networkx pandas numpy matplotlib cdlib

import urllib.request
import tarfile
import os
import time
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import networkx as nx
from collections import Counter

warnings.filterwarnings('ignore')

# ══════════════════════════════════════════════════════════════
#  PARTIE 1 — COLLECTE DES DONNÉES
# ══════════════════════════════════════════════════════════════

print("=" * 60)
print("  PARTIE 1 : COLLECTE DES DONNÉES")
print("=" * 60)

# ── 1.1  Téléchargement ───────────────────────────────────────
URL      = ("http://konect.cc/files/download.tsv."
            "petster-friendships-hamster.tar.bz2")
ARCHIVE  = "hamsterster.tar.bz2"
EDGE_FILE = "petster-friendships-hamster/out.petster-friendships-hamster-uniq"

if not os.path.exists(EDGE_FILE):
    print(f"\n[1/3] Téléchargement depuis KONECT...")
    urllib.request.urlretrieve(URL, ARCHIVE)
    print("[2/3] Extraction de l'archive...")
    with tarfile.open(ARCHIVE, "r:bz2") as tar:
        tar.extractall(".")
    print("[3/3] Extraction terminée.")
else:
    print("Dataset déjà présent localement.")

# ── 1.2  Construction du graphe ───────────────────────────────
print("\nConstruction du graphe NetworkX...")
G = nx.Graph()

with open(EDGE_FILE, 'r') as f:
    for line in f:
        line = line.strip()
        if line.startswith('%') or line == '':
            continue
        parts = line.split()
        if len(parts) >= 2:
            u, v = int(parts[0]), int(parts[1])
            if u != v:                  # ignorer les self-loops
                G.add_edge(u, v)

# ── 1.3  Résumé ───────────────────────────────────────────────
print("\n--- Résumé du réseau ---")
print(f"  Plateforme   : Hamsterster.com (réseau social de propriétaires de hamsters)")
print(f"  Nœuds        : {G.number_of_nodes():,}  (utilisateurs)")
print(f"  Arêtes       : {G.number_of_edges():,}  (relations d'amitié)")
print(f"  Type         : Non-dirigé, non-pondéré")
print(f"  Densité      : {nx.density(G):.6f}")
print(f"  Connexe ?    : {nx.is_connected(G)}")

# Sauvegarde locale
nx.write_edgelist(G, "hamsterster_edgelist.csv", delimiter=",", data=False)
print("\nRéseau sauvegardé → hamsterster_edgelist.csv")


# ══════════════════════════════════════════════════════════════
#  PARTIE 2 — ANALYSE DU RÉSEAU
# ══════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("  PARTIE 2 : ANALYSE DU RÉSEAU")
print("=" * 60)

# Extraction de la composante géante (GCC)
components = list(nx.connected_components(G))
GCC_nodes  = max(components, key=len)
GCC        = G.subgraph(GCC_nodes).copy()
print(f"\n→ Travail sur la GCC : {GCC.number_of_nodes():,} nœuds, "
      f"{GCC.number_of_edges():,} arêtes")

# ── 2.1  Distribution des degrés ─────────────────────────────
print("\n--- 2.1 Distribution des degrés ---")
degrees = [d for _, d in G.degree()]
deg_series = pd.Series(degrees)

print(f"  Degré moyen    : {np.mean(degrees):.2f}")
print(f"  Degré médian   : {np.median(degrees):.0f}")
print(f"  Degré max      : {np.max(degrees)}")
print(f"  Degré min      : {np.min(degrees)}")
print(f"  Écart-type     : {np.std(degrees):.2f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(degrees, bins=60, color='steelblue', edgecolor='white', linewidth=0.5)
axes[0].set_xlabel("Degré", fontsize=12)
axes[0].set_ylabel("Fréquence", fontsize=12)
axes[0].set_title("Distribution des degrés", fontsize=14)
axes[0].axvline(np.mean(degrees), color='red', linestyle='--',
                label=f"Moyenne = {np.mean(degrees):.1f}")
axes[0].legend()

deg_count = Counter(degrees)
x_vals = sorted(deg_count.keys())
y_vals = [deg_count[k] for k in x_vals]
axes[1].loglog(x_vals, y_vals, 'o', color='darkorange', markersize=4, alpha=0.7)
axes[1].set_xlabel("Degré (log)", fontsize=12)
axes[1].set_ylabel("Fréquence (log)", fontsize=12)
axes[1].set_title("Distribution log-log (loi de puissance)", fontsize=14)
axes[1].grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.savefig("fig1_degree_distribution.png", dpi=150, bbox_inches='tight')
#plt.show()
print("  → fig1_degree_distribution.png sauvegardée")

# ── 2.2  Composants connectés ─────────────────────────────────
print("\n--- 2.2 Composants connectés ---")
comp_sizes = sorted([len(c) for c in components], reverse=True)

print(f"  Nombre de composants      : {len(components)}")
print(f"  Taille GCC                : {comp_sizes[0]} nœuds "
      f"({comp_sizes[0]/G.number_of_nodes()*100:.1f}%)")
if len(comp_sizes) > 1:
    print(f"  Autres composants (tailles): {comp_sizes[1:]}")

# ── 2.3  Analyse des chemins ─────────────────────────────────
print("\n--- 2.3 Analyse des chemins (sur GCC) ---")
print("  Calcul du diamètre et de la longueur moyenne...")

diameter     = nx.diameter(GCC)
avg_path_len = nx.average_shortest_path_length(GCC)
radius       = nx.radius(GCC)

# Comparaison réseau aléatoire (Erdős–Rényi)
n  = GCC.number_of_nodes()
m  = GCC.number_of_edges()
p  = 2 * m / (n * (n - 1))
L_rand = np.log(n) / np.log(max(n * p, 1))

print(f"  Diamètre                  : {diameter}")
print(f"  Longueur moyenne          : {avg_path_len:.4f}")
print(f"  Rayon                     : {radius}")
print(f"  L_aléatoire (E-R estim.)  : {L_rand:.4f}")
print(f"  Rapport L_réel/L_aléat.   : {avg_path_len/L_rand:.3f}")
print(f"  Propriété 'petit monde'   : "
      f"{'OUI ✓' if avg_path_len/L_rand < 2 else 'Partiel'}")

eccentricities = list(nx.eccentricity(GCC).values())
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(eccentricities,
        bins=range(min(eccentricities), max(eccentricities)+2),
        color='teal', edgecolor='white', align='left')
ax.set_xlabel("Excentricité", fontsize=12)
ax.set_ylabel("Nombre de nœuds", fontsize=12)
ax.set_title("Distribution des excentricités (GCC)", fontsize=14)
ax.axvline(diameter, color='red',  linestyle='--', label=f"Diamètre = {diameter}")
ax.axvline(radius,   color='blue', linestyle='--', label=f"Rayon = {radius}")
ax.legend()
plt.tight_layout()
plt.savefig("fig2_paths.png", dpi=150, bbox_inches='tight')
#plt.show()
print("  → fig2_paths.png sauvegardée")

# ── 2.4  Clustering & Densité ─────────────────────────────────
print("\n--- 2.4 Coefficient de clustering & Densité ---")

avg_clustering = nx.average_clustering(GCC)
transitivity   = nx.transitivity(GCC)
density        = nx.density(GCC)

# Clustering d'un graphe aléatoire de référence
G_rand = nx.erdos_renyi_graph(n, p, seed=42)
rand_cc = nx.average_clustering(G_rand)

print(f"  Clustering moyen (réel)   : {avg_clustering:.6f}")
print(f"  Transitivité              : {transitivity:.6f}")
print(f"  Clustering aléatoire E-R  : {rand_cc:.6f}")
print(f"  Ratio Cc/Cc_rand          : {avg_clustering/rand_cc:.1f}x")
print(f"  Densité                   : {density:.6f}")
print(f"  Small-world confirmé ?    : "
      f"{'OUI ✓' if avg_clustering/rand_cc > 5 else 'Partiel'}")

local_cc = list(nx.clustering(GCC).values())
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(local_cc, bins=50, color='mediumseagreen', edgecolor='white')
ax.set_xlabel("Coefficient de clustering local", fontsize=12)
ax.set_ylabel("Nombre de nœuds", fontsize=12)
ax.set_title("Distribution du coefficient de clustering", fontsize=14)
ax.axvline(avg_clustering, color='red', linestyle='--',
           label=f"Moyenne = {avg_clustering:.3f}")
ax.legend()
plt.tight_layout()
plt.savefig("fig3_clustering.png", dpi=150, bbox_inches='tight')
plt.show()
print("  → fig3_clustering.png sauvegardée")

# ── 2.5  Centralité ──────────────────────────────────────────
print("\n--- 2.5 Analyse de la centralité ---")

deg_centrality = nx.degree_centrality(GCC)
print("  Calcul betweenness (approximé k=300)...")
bet_centrality = nx.betweenness_centrality(GCC, k=300, seed=42)
clo_centrality = nx.closeness_centrality(GCC)
pagerank       = nx.pagerank(GCC, alpha=0.85)
print("  Calcul eigenvector...")
eig_centrality = nx.eigenvector_centrality(GCC, max_iter=500)

def top10(d, name):
    top = sorted(d.items(), key=lambda x: x[1], reverse=True)[:10]
    df  = pd.DataFrame(top, columns=['Nœud', name])
    df[name] = df[name].round(6)
    return df

print("\n  Top 10 — Degree Centrality :")
print(top10(deg_centrality, 'Degree').to_string(index=False))
print("\n  Top 10 — Betweenness Centrality :")
print(top10(bet_centrality, 'Betweenness').to_string(index=False))
print("\n  Top 10 — Closeness Centrality :")
print(top10(clo_centrality, 'Closeness').to_string(index=False))
print("\n  Top 10 — PageRank :")
print(top10(pagerank, 'PageRank').to_string(index=False))

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
centralities = {
    'Degree Centrality':      deg_centrality,
    'Betweenness Centrality': bet_centrality,
    'Closeness Centrality':   clo_centrality,
    'PageRank':               pagerank,
}
colors = ['steelblue', 'darkorange', 'seagreen', 'mediumpurple']
for ax, (title, cent), color in zip(axes.flatten(),
                                    centralities.items(), colors):
    vals = list(cent.values())
    ax.hist(vals, bins=60, color=color, edgecolor='white', linewidth=0.4)
    ax.set_title(title, fontsize=12)
    ax.set_xlabel("Score", fontsize=10)
    ax.set_ylabel("Fréquence", fontsize=10)
    ax.axvline(np.mean(vals), color='red', linestyle='--',
               label=f"Moy={np.mean(vals):.4f}")
    ax.legend(fontsize=9)

plt.suptitle("Distributions des mesures de centralité (GCC)", fontsize=14)
plt.tight_layout()
plt.savefig("fig4_centrality.png", dpi=150, bbox_inches='tight')
plt.show()
print("  → fig4_centrality.png sauvegardée")


# ══════════════════════════════════════════════════════════════
#  PARTIE 3 — DÉTECTION DE COMMUNAUTÉS
# ══════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("  PARTIE 3 : DÉTECTION DE COMMUNAUTÉS")
print("=" * 60)

try:
    from cdlib import algorithms, evaluation
    import cdlib
    print(f"\nCDlib version : {cdlib.__version__}")
except ImportError:
    print("\n  CDlib non installé. Lance : pip install cdlib")
    import sys; sys.exit(1)

G_comm = GCC.copy()

# ── Algo 1 : Label Propagation ────────────────────────────────
print("\n--- Algo 1 : Label Propagation ---")
t0 = time.time()
lp_comms = algorithms.label_propagation(G_comm)
t_lp = time.time() - t0
sizes_lp = sorted([len(c) for c in lp_comms.communities], reverse=True)
mod_lp   = lp_comms.newman_girvan_modularity().score
print(f"  Communautés : {len(lp_comms.communities)} | "
      f"Modularité : {mod_lp:.4f} | Temps : {t_lp:.2f}s")

# ── Algo 2 : Louvain ─────────────────────────────────────────
print("\n--- Algo 2 : Louvain ---")
t0 = time.time()
louvain_comms = algorithms.louvain(G_comm, seed=42)
t_lv = time.time() - t0
sizes_lv = sorted([len(c) for c in louvain_comms.communities], reverse=True)
mod_lv   = louvain_comms.newman_girvan_modularity().score
print(f"  Communautés : {len(louvain_comms.communities)} | "
      f"Modularité : {mod_lv:.4f} | Temps : {t_lv:.2f}s")

# ── Algo 3 : Infomap ─────────────────────────────────────────
print("\n--- Algo 3 : Infomap ---")
t0 = time.time()
infomap_comms = algorithms.infomap(G_comm)
t_im = time.time() - t0
sizes_im = sorted([len(c) for c in infomap_comms.communities], reverse=True)
mod_im   = infomap_comms.newman_girvan_modularity().score
print(f"  Communautés : {len(infomap_comms.communities)} | "
      f"Modularité : {mod_im:.4f} | Temps : {t_im:.2f}s")

# ── Algo 4 : Greedy Modularity (Bonus) ───────────────────────
print("\n--- Algo 4 : Greedy Modularity (Bonus) ---")
t0 = time.time()
greedy_comms = algorithms.greedy_modularity(G_comm)
t_gm = time.time() - t0
sizes_gm = sorted([len(c) for c in greedy_comms.communities], reverse=True)
mod_gm   = greedy_comms.newman_girvan_modularity().score
print(f"  Communautés : {len(greedy_comms.communities)} | "
      f"Modularité : {mod_gm:.4f} | Temps : {t_gm:.2f}s")

# ── Tableau comparatif ────────────────────────────────────────
print("\n--- Tableau comparatif ---")
comparison_df = pd.DataFrame({
    'Algorithme':     ['Label Propagation', 'Louvain',
                       'Infomap',           'Greedy Modularity'],
    'Nb Communautés': [len(lp_comms.communities),
                       len(louvain_comms.communities),
                       len(infomap_comms.communities),
                       len(greedy_comms.communities)],
    'Modularité':     [round(mod_lp,4), round(mod_lv,4),
                       round(mod_im,4), round(mod_gm,4)],
    'Taille max':     [sizes_lp[0], sizes_lv[0],
                       sizes_im[0], sizes_gm[0]],
    'Taille min':     [sizes_lp[-1], sizes_lv[-1],
                       sizes_im[-1], sizes_gm[-1]],
    'Temps (s)':      [round(t_lp,2), round(t_lv,2),
                       round(t_im,2), round(t_gm,2)],
})
print(comparison_df.to_string(index=False))

# ── NMI entre partitions ─────────────────────────────────────
print("\n--- Similarité NMI entre partitions ---")
pairs = [
    ('Label Propagation', lp_comms,     'Louvain',  louvain_comms),
    ('Label Propagation', lp_comms,     'Infomap',  infomap_comms),
    ('Louvain',           louvain_comms,'Infomap',  infomap_comms),
]
for n1, c1, n2, c2 in pairs:
    try:
        nmi = evaluation.normalized_mutual_information(c1, c2)
        print(f"  NMI({n1}, {n2}) = {nmi.score:.4f}")
    except Exception as e:
        print(f"  NMI({n1}, {n2}) — erreur : {e}")

# ── Visualisation tailles des communautés ────────────────────
def plot_comm_sizes(comms, title, color, ax):
    sizes = sorted([len(c) for c in comms.communities], reverse=True)
    ax.bar(range(len(sizes)), sizes, color=color,
           edgecolor='white', linewidth=0.3)
    ax.set_xlabel("Communauté (rang)", fontsize=10)
    ax.set_ylabel("Taille", fontsize=10)
    ax.set_title(title, fontsize=12)
    ax.text(0.97, 0.95,
            f"N={len(sizes)}\nMax={sizes[0]}\nMéd={int(np.median(sizes))}",
            transform=ax.transAxes, ha='right', va='top', fontsize=9,
            bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
plot_comm_sizes(lp_comms,     "Label Propagation", 'steelblue',    axes[0,0])
plot_comm_sizes(louvain_comms,"Louvain",            'darkorange',   axes[0,1])
plot_comm_sizes(infomap_comms,"Infomap",            'seagreen',     axes[1,0])
plot_comm_sizes(greedy_comms, "Greedy Modularity",  'mediumpurple', axes[1,1])
plt.suptitle("Distribution des tailles de communautés", fontsize=14)
plt.tight_layout()
plt.savefig("fig5_community_sizes.png", dpi=150, bbox_inches='tight')
plt.show()
print("  → fig5_community_sizes.png sauvegardée")

# ── Graphe colorié Louvain (top 400 nœuds) ───────────────────
print("\nGénération du graphe colorié (top 400 nœuds)...")
top_nodes    = sorted(GCC.degree(), key=lambda x: x[1], reverse=True)[:400]
top_node_ids = [n for n, _ in top_nodes]
H            = GCC.subgraph(top_node_ids).copy()

node_color_map = {}
for i, comm in enumerate(louvain_comms.communities):
    for node in comm:
        node_color_map[node] = i

palette = [cm.tab20(node_color_map.get(n, 0) % 20) for n in H.nodes()]

fig, ax = plt.subplots(figsize=(12, 10))
pos = nx.spring_layout(H, seed=42, k=0.4)
nx.draw_networkx_nodes(H, pos, node_color=palette,
                       node_size=35, alpha=0.85, ax=ax)
nx.draw_networkx_edges(H, pos, alpha=0.15,
                       edge_color='gray', width=0.5, ax=ax)
ax.set_title("Réseau Hamsterster — Top 400 nœuds colorés par communauté (Louvain)",
             fontsize=13)
ax.axis('off')
plt.tight_layout()
plt.savefig("fig6_graph_louvain.png", dpi=150, bbox_inches='tight')
plt.show()
print("  → fig6_graph_louvain.png sauvegardée")

# ══════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("  ANALYSE COMPLÈTE TERMINÉE")
print("  Figures : fig1 à fig6 sauvegardées dans le dossier courant")
print("=" * 60)
