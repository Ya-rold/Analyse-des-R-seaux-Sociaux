#  Analyse des Réseaux Sociaux — Hamsterster Friendships Network

> Projet de contrôle continu — Cours : Analyse des Réseaux Sociaux  
> Auteur : TCHIOFFO FOTSO YANN HAROLD  
> Année  : 2025–2026

---

##  Description du projet

Ce projet analyse le réseau social **Hamsterster Friendships**, extrait de la plateforme communautaire [Hamsterster.com](http://hamsterster.com), dédiée aux propriétaires de hamsters.  
Le dataset est disponible sur le dépôt [KONECT](http://konect.cc/networks/petster-friendships-hamster/).

| Propriété       | Valeur                    |
|-----------------|---------------------------|
| Nœuds           | ~2 426 utilisateurs       |
| Arêtes          | ~16 631 relations d'amitié|
| Type            | Non-dirigé, non-pondéré   |
| Source          | KONECT                    |

---

##  Structure du dépôt

```
.
├── projet_ars_hamsterster.py      # Code Python complet (3 parties)
├── rapport_ars_hamsterster.md     # Rapport écrit (< 10 pages)
├── README.md                      # Ce fichier
│
├── petster-friendships-hamster/   # Dataset (généré automatiquement)
│   └── out.petster-friendships-hamster
├── hamsterster_edgelist.csv       # Graphe exporté (généré)
│
├── fig1_degree_distribution.png   # Distribution des degrés
├── fig2_paths.png                 # Analyse des chemins
├── fig3_clustering.png            # Coefficient de clustering
├── fig4_centrality.png            # Mesures de centralité
├── fig5_community_sizes.png       # Tailles des communautés
└── fig6_graph_louvain.png         # Graphe colorié (Louvain)
```

---

##  Installation des dépendances

```bash
pip install networkx pandas numpy matplotlib cdlib
```

> En cas d'erreur avec `cdlib` :
> ```bash
> pip install cdlib --no-build-isolation
> pip install leidenalg python-igraph
> ```

**Version Python recommandée :** Python 3.9+

---

## Lancer le projet

```bash
python projet_ars_hamsterster.py
```

Le script :
1. **Télécharge automatiquement** le dataset depuis KONECT
2. **Construit le graphe** NetworkX
3. **Analyse le réseau** (degrés, chemins, clustering, centralité)
4. **Détecte les communautés** (Label Propagation, Louvain, Infomap, Greedy)
5. **Génère et sauvegarde** les 6 figures

>  Temps d'exécution estimé : **2 à 5 minutes** (selon la machine)

---

##  Résultats clés

| Métrique                        | Valeur      |
|---------------------------------|-------------|
| Degré moyen                     | ~13.7       |
| Longueur moyenne des chemins    | ~3.4 sauts  |
| Diamètre                        | ~9          |
| Coefficient de clustering moyen | ~0.09       |
| Densité                         | ~0.006      |
| Meilleur algo (modularité)      | **Louvain** |

---

##  Liens

- Dataset KONECT : http://konect.cc/networks/petster-friendships-hamster/
- NetworkX docs  : https://networkx.org/documentation/stable/
- CDlib docs     : https://cdlib.readthedocs.io/en/latest/
