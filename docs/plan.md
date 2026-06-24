# Cursus « Introduction à Python » — Eiffage Lima

Document interne (FR). Le contenu des notebooks est en espagnol.

## Objectif

Former des débutants complets d'une entreprise de génie civil à Python, **entièrement
dans le navigateur** via JupyterLite/Pyodide (déployé sur GitHub Pages, aucune installation).
4 h prévues, mais l'enjeu est le **cursus complet comme ressource** : la séance live ne
couvre qu'une partie, le reste sert d'auto-formation.

## Contraintes

- **Tout doit tourner en live dans Pyodide.** On écarte pour l'instant ce qui ne marche pas
  dans le navigateur : `requests`, fetch web (CORS), fabrication d'API (serveur impossible).
- Données et HTML **embarqués** dans `content/datos/` (aucun accès réseau).
- **Un corrigé séparé par module** dans `content/soluciones/`.
- Public débutant, ton accessible, exemples teintés génie civil.

## Stack disponible dans Pyodide

stdlib complète, `numpy`, `pandas`, `matplotlib`, `scipy`, `scikit-learn`, `beautifulsoup4` (parsing).
Installation côté navigateur via `%pip install …` (piplite) quand nécessaire.

## Arborescence

```
README.md                 # ES — accueil apprenants
docs/plan.md              # FR — ce document
content/
  00_bienvenida.ipynb … 15_proximos_pasos.ipynb
  soluciones/NN_*.ipynb   # un corrigé par module
  datos/                  # materiales.csv, ejemplo_obra.html
scripts/build_notebooks.py   # générateur (source de vérité des notebooks)
```

## Modules

### Parte A — Fundamentos (tronc commun, cœur du live)

| # | Notebook | Contenu |
|---|----------|---------|
| 00 | bienvenida | Fonctionnement d'un notebook, exécuter une cellule, sauvegarder, sommaire |
| 01 | consola | REPL, Python calculatrice, `print()`, premières commandes |
| 02 | variables_tipos | Variables, `str/int/float/bool`, f-strings, `type()`, conversions, `input()` |
| 03 | operadores | Arithmétiques, `% // **`, comparaison, logiques |
| 04 | control | `if/elif/else`, `while`, `for`, `range()`, indentation |
| 05 | colecciones | Listas, tuplas, diccionarios, conjuntos |
| 06 | funciones | `def`, arguments, `return`, portée ; mini-projet presupuesto |
| 07 | clases_poo | Classes, attributs, méthodes ; exemple génie civil |
| 08 | modulos | `import`, stdlib (`math`, `random`, `datetime`) |

### Parte B — Python aplicado (ressources)

| # | Notebook | Contenu |
|---|----------|---------|
| 09 | numpy | Arrays, calcul vectorisé, slicing, agrégations |
| 10 | pandas | `DataFrame` : explorer (describe), `.loc`/`.iloc`, filtres multiples, tri, `groupby.agg`, valeurs manquantes, `merge` |
| 11 | visualizacion | matplotlib : barres, lignes, histogrammes, nuages, `subplots`, camembert, savefig + personnalisation |
| 12 | simulacion | Monte Carlo (flèche de poutre) **+ solveurs SciPy** : système linéaire (`linalg.solve`), équation non linéaire (Manning, `brentq`), EDO (`solve_ivp`) |
| 13 | machine_learning | scikit-learn : classification des fleurs d'iris (`load_iris`, jeu intégré) |
| 14 | web_scraping | BeautifulSoup sur `ejemplo_obra.html` embarqué |

### Anexo

| # | Notebook | Contenu |
|---|----------|---------|
| 15 | proximos_pasos | Installer Python en local, venv, VS Code, et « pour aller plus loin » : APIs/requests et FastAPI (hors navigateur) |

**Séance live (~4 h) suggérée** : 00 → 08, plus une démo au choix (11 ou 13).

## Hors périmètre (pour l'instant)

- `requests` et consommation/fabrication d'API : reportés (module 15 les mentionne comme
  prochaine étape, à faire en Python local).
- `jupyterlab-lsp` / intellisense avancée : non retenu.

## Génération

Les notebooks sont produits par `scripts/build_notebooks.py` (source unique, JSON valide
garanti). Les apprenants éditent dans le navigateur (localStorage), donc régénérer les
fichiers du repo n'écrase aucun travail.
