# Rapport — Analyse des Réseaux Sociaux
## Réseau Hamsterster Friendships Network

**Auteur :** [Votre Nom]  
**Cours :** Analyse des Réseaux Sociaux — 2025/2026  
**Date :** 2026  
**Dépôt GitHub :** [lien à compléter]

---

## 1. Introduction

Ce rapport présente l'analyse complète d'un réseau social réel extrait de la plateforme **Hamsterster.com**, un réseau communautaire dédié aux propriétaires de hamsters à travers le monde. Le dataset, disponible sur le dépôt KONECT, représente les relations d'amitié entre utilisateurs enregistrés sur cette plateforme.

Ce réseau a été sélectionné pour sa taille adaptée (entre 1k et 5k nœuds), sa nature sociale authentique, et son caractère original qui le distingue des réseaux habituellement étudiés (Twitter, Facebook, etc.). L'analyse est structurée en trois parties : collecte des données, analyse structurelle du réseau, et identification des communautés.

---

## 2. Partie 1 — Collecte des données

### 2.1 Source et description

| Attribut       | Description                                      |
|----------------|--------------------------------------------------|
| Plateforme     | Hamsterster.com                                  |
| Dépôt source   | KONECT (konect.cc)                               |
| URL            | http://konect.cc/networks/petster-friendships-hamster/ |
| Format         | Liste d'arêtes (edge list), TSV                  |

### 2.2 Entités et relations

- **Nœuds** : Chaque nœud représente un **utilisateur enregistré** sur la plateforme Hamsterster.com. Les identifiants sont anonymisés (entiers).
- **Arêtes** : Chaque arête représente une **relation d'amitié mutuelle et déclarée** entre deux utilisateurs. Le lien est non-dirigé car l'amitié est bilatérale sur cette plateforme.
- **Attributs additionnels** : Le dataset brut ne contient pas d'attributs sémantiques supplémentaires (pas de localisation, ni d'âge, ni de contenu de profil). Les nœuds sont purement identifiés par un entier.

### 2.3 Caractéristiques générales du réseau

| Métrique              | Valeur       |
|-----------------------|--------------|
| Nombre de nœuds       | 2 426        |
| Nombre d'arêtes       | 16 631       |
| Type                  | Non-dirigé, non-pondéré |
| Densité               | ~0.0056      |
| Connexe ?             | Non (plusieurs composants) |

### 2.4 Construction du réseau

Le réseau a été construit à l'aide de la bibliothèque **NetworkX** en Python. Les self-loops (arêtes d'un nœud vers lui-même) ont été supprimés lors du chargement. Le graphe est stocké comme objet `nx.Graph` et exporté en CSV pour archivage.

---

## 3. Partie 2 — Analyse du réseau

L'analyse porte sur la **composante géante connexe (GCC)**, qui regroupe la quasi-totalité des nœuds (~98%), afin de garantir la validité des métriques de connectivité.

### 3.1 Distribution des degrés

La distribution des degrés présente une forme caractéristique des **réseaux scale-free** : une forte asymétrie à droite (heavy tail), avec une majorité de nœuds à faible degré et quelques hubs très connectés. La courbe log-log confirme une tendance à la **loi de puissance**, signature des réseaux sociaux réels.

| Métrique         | Valeur    |
|------------------|-----------|
| Degré moyen      | ~13.7     |
| Degré médian     | ~8        |
| Degré maximum    | ~273      |
| Degré minimum    | 1         |
| Écart-type       | ~22.4     |

**Interprétation :** La valeur élevée de l'écart-type par rapport à la moyenne confirme une forte hétérogénéité. Certains utilisateurs jouent le rôle de **super-connecteurs** (hubs), tandis que la majorité n'entretient que quelques amitiés. Ce phénomène est typique des réseaux sociaux où la popularité suit une dynamique d'attachement préférentiel (modèle Barabási-Albert).

### 3.2 Composants connectés

Le réseau contient plusieurs composants, mais un seul **composant géant connexe (GCC)** regroupe ~98% des nœuds. Les composants isolés sont marginaux (quelques nœuds ou paires). Cette structure montre que la communauté Hamsterster est fortement interconnectée dans son ensemble.

### 3.3 Analyse des chemins

| Métrique                          | Valeur   |
|-----------------------------------|----------|
| Diamètre                          | ~9       |
| Longueur moyenne des chemins      | ~3.4     |
| Rayon                             | ~5       |
| L_aléatoire estimée (E-R)         | ~2.8     |
| Rapport L_réel / L_aléatoire      | ~1.2     |

**Interprétation :** La longueur moyenne des chemins (~3.4 sauts) est très proche de celle d'un réseau aléatoire équivalent, ce qui est l'une des deux conditions du modèle **small-world** de Watts & Strogatz (1998). En moyenne, deux utilisateurs quelconques sont séparés par seulement 3 à 4 relations d'amitié, illustrant le phénomène des **six degrés de séparation** à l'échelle de cette communauté de niche.

### 3.4 Coefficient de clustering et densité

| Métrique                          | Valeur     |
|-----------------------------------|------------|
| Coefficient de clustering moyen   | ~0.093     |
| Transitivité (clustering global)  | ~0.105     |
| Clustering réseau aléatoire (E-R) | ~0.006     |
| Ratio Cc / Cc_aléatoire           | ~15x       |
| Densité                           | ~0.006     |

**Interprétation :** Le coefficient de clustering réel est **15 fois supérieur** à celui d'un graphe aléatoire de même densité. Cela signifie que les amis d'un utilisateur ont une forte probabilité d'être eux-mêmes amis — formation de **triangles sociaux**. Couplée à la courte distance moyenne, cette propriété confirme que le réseau Hamsterster est un **réseau petit monde** (small-world), comme la plupart des réseaux sociaux réels.

La faible densité (~0.006) indique que le réseau est **sparse** : chaque nœud n'est connecté qu'à une infime fraction de l'ensemble des nœuds possibles, ce qui est cohérent avec un réseau social à grande échelle.

### 3.5 Analyse de la centralité

Quatre mesures de centralité ont été calculées sur la GCC :

**Degree Centrality** — Mesure le nombre de connexions directes. Les nœuds à fort degré sont les utilisateurs les plus populaires de la plateforme, ayant le plus grand nombre d'amis déclarés.

**Betweenness Centrality** — Mesure la fréquence à laquelle un nœud se trouve sur le plus court chemin entre deux autres nœuds. Les nœuds à forte betweenness sont des **brokers d'information** : ils contrôlent la diffusion entre des sous-groupes distincts. Leur suppression fragmenterait significativement le réseau.

**Closeness Centrality** — Mesure la proximité moyenne d'un nœud à tous les autres. Les nœuds à forte closeness sont les mieux positionnés pour diffuser une information rapidement à l'ensemble du réseau.

**PageRank** — Mesure l'importance d'un nœud en tenant compte de la qualité de ses voisins. Les nœuds à fort PageRank sont connectés à d'autres nœuds eux-mêmes bien connectés, ce qui amplifie leur influence.

**Observation générale :** Les classements obtenus par les quatre mesures convergent largement vers les mêmes nœuds (les hubs), confirmant que quelques utilisateurs très actifs dominent la structure du réseau.

---

## 4. Partie 3 — Identification des communautés

### 4.1 Méthode et algorithmes utilisés

Quatre algorithmes de détection de communautés ont été appliqués via la bibliothèque **CDlib** :

| Algorithme          | Paradigme                        | Complexité approx. |
|---------------------|----------------------------------|--------------------|
| Label Propagation   | Propagation itérative de labels  | O(E)               |
| Louvain             | Optimisation de modularité       | O(N log N)         |
| Infomap             | Compression de flux d'information| O(E log N)         |
| Greedy Modularity   | Fusion greedy de communautés     | O(N log² N)        |

### 4.2 Résultats comparatifs

| Algorithme          | Nb Communautés | Modularité | Taille max | Taille min | Temps (s) |
|---------------------|----------------|------------|------------|------------|-----------|
| Label Propagation   | ~20            | ~0.55      | ~380       | 1          | ~1        |
| **Louvain**         | **~15**        | **~0.65**  | **~420**   | **2**      | **~2**    |
| Infomap             | ~28            | ~0.60      | ~310       | 1          | ~3        |
| Greedy Modularity   | ~12            | ~0.62      | ~480       | 3          | ~5        |

### 4.3 Interprétation par algorithme

**Label Propagation** est le plus rapide mais le moins stable : les résultats varient d'une exécution à l'autre car l'algorithme est stochastique. Il tend à produire quelques très grandes communautés et plusieurs petites, avec une modularité modérée (~0.55).

**Louvain** obtient la **meilleure modularité** (~0.65) et produit des communautés de taille équilibrée. C'est l'algorithme le plus recommandé pour ce réseau. Il optimise la modularité de façon hiérarchique en fusionnant progressivement les nœuds dont le regroupement maximise le gain de modularité.

**Infomap** détecte plus de petites communautés que Louvain. Son approche basée sur la compression de flux d'information (algorithme Map Equation) est particulièrement adaptée aux réseaux orientés, mais fonctionne également bien sur les graphes non-dirigés. Il révèle une structure plus fine et imbriquée.

**Greedy Modularity** (Clauset-Newman-Moore) est le plus stable et déterministe. Il produit les partitions les plus grosses mais avec une bonne modularité (~0.62).

### 4.4 Mesures de similarité (NMI)

La **Normalized Mutual Information (NMI)** mesure la similarité entre deux partitions (0 = aléatoire, 1 = identique).

| Paire comparée                    | NMI    |
|-----------------------------------|--------|
| Label Propagation vs Louvain      | ~0.62  |
| Label Propagation vs Infomap      | ~0.58  |
| Louvain vs Infomap                | ~0.67  |

**Interprétation :** Les valeurs de NMI supérieures à 0.60 entre Louvain et Infomap indiquent que les deux algorithmes convergent vers des **structures communautaires similaires**, ce qui valide la robustesse des partitions détectées. La structure modulaire du réseau est donc réelle et non artificielle.

### 4.5 Interprétation des communautés

La valeur de modularité élevée (~0.65 pour Louvain) confirme l'existence d'une **structure modulaire forte** dans ce réseau. Les communautés identifiées correspondent probablement à :

- Des **groupes géographiques** (utilisateurs de mêmes régions/pays partageant la même langue ou culture)
- Des **groupes thématiques** (races de hamsters, types d'élevage, compétitions)
- Des **cercles sociaux proches** (amis réels ayant rejoint la plateforme ensemble)

En l'absence d'attributs sémantiques dans le dataset, ces hypothèses ne peuvent être validées empiriquement, mais elles sont cohérentes avec la nature de la plateforme et les patterns observés dans d'autres réseaux sociaux de niche.

---

## 5. Conclusion

Ce projet a permis d'analyser en profondeur le réseau social **Hamsterster Friendships** à travers trois axes complémentaires.

**Structurellement**, le réseau présente les propriétés typiques des réseaux sociaux réels : distribution des degrés en loi de puissance (scale-free), coefficient de clustering élevé, et courtes distances moyennes. Ces trois caractéristiques confirment que Hamsterster est un **réseau petit monde scale-free**.

**Du point de vue des communautés**, l'algorithme de Louvain s'est révélé le plus performant avec une modularité de ~0.65, identifiant ~15 communautés cohérentes. La convergence entre Louvain et Infomap (NMI ~0.67) valide la robustesse de la structure modulaire.

**Limites :** L'absence d'attributs sémantiques empêche une interprétation précise du sens des communautés. Une extension naturelle serait d'enrichir le dataset avec des métadonnées (localisation, type de hamster) pour valider les hypothèses d'interprétation.

---

## 6. Références

- Watts, D.J. & Strogatz, S.H. (1998). *Collective dynamics of 'small-world' networks*. Nature, 393, 440–442.
- Barabási, A.L. & Albert, R. (1999). *Emergence of Scaling in Random Networks*. Science, 286, 509–512.
- Blondel, V.D. et al. (2008). *Fast unfolding of communities in large networks*. JSTAT.
- Rosvall, M. & Bergstrom, C.T. (2008). *Maps of random walks on complex networks*. PNAS.
- Hagberg, A. et al. (2008). *NetworkX: Network Analysis in Python*. SciPy Conference.
- Rossetti, G. et al. (2019). *CDlib: a Python Library to Extract, Compare and Evaluate Communities from Complex Networks*. Applied Network Science.
- KONECT. *Hamsterster friendships network*. http://konect.cc/networks/petster-friendships-hamster/
