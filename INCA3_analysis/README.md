# INCA3 Analysis Project

## Description

Ce projet analyse les données de consommation alimentaire en lien avec l'étude INCA3. Il identifie les tendances de consommation et propose des recommandations pour D4G.

## Structure du Répertoire

- **data/** : Contient les fichiers de données utilisés pour les analyses, tels que :
  
  - `conso-compo-alim-vf-mad-datagouv2021.csv`
  
  - `conso-gpe-inca3.csv`
  
  - `occasions.csv`

- **doc/** : Inclut les documents que j'ai utilisé pour prise de réference  :
  
  - `notice-utilisateurs-donnees-inca3-data.gouv.pdf`
  
  - `thesaurus-inca3-data.gouv.pdf`

- **notebook/** : Contient le notebook  principal pour l'analyse :
  
  - `inca3_analysis_d4g.ipynb`

- **outputs/** : Stocke les graphiques générés dans le notebook stockés par fichier analysés 


## Vérification du Répertoire

Assurez-vous d'être dans le répertoire principal du projet, nommé **INCA3_ANALYSIS**. Pour vérifier; exécutez la commande suivante :

```bash
ls
```

Vous devriez trouver tous les folders/file du répertoire qui sont les suivants :

- `data/`
- `doc/`
- `notebook/`
- `outputs/`
- `requirements.txt`


## Prérequis

Avant d'exécuter le notebook, assurez-vous que les dépendances nécessaires sont installées. Vous pouvez les installer via `pip` :

```bash
pip install -r requirements.txt
```

## Utilisation

1. Lancez Jupyter Notebook :

```bash
python -m notebook 

```

2. Ouvrez le fichier `inca3_analysis_d4g.ipynb` dans le dossier `notebook/`.

3. Exécutez les cellules une par une pour suivre les étapes des analyses et générer les visualisations, ou exécutez l'ensemble des cellules d'un seul coup pour tout reproduire.


**Note :** Toutes les étapes et résultats détaillés sont spécifiés dans le notebook.

## License 

![alt text](outputs/Dry_for_good.png)