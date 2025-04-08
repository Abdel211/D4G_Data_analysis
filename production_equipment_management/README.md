# Simulation de Cycle de Production

Cet exercice est un projet qui permet de simuler un cycle de production avec plusieurs équipements et étapes. 

L'IHM est construite à l'aide de la bibliothèque **Tkinter** et améliorée visuellement grâce à **ttkbootstrap**.



## Fonctionnalités développées 

- Configuration des paramètres de simulation selon notre choix:
 
  - Nombre d'équipements
  
  - Nombre d'étapes
  
  - Heure de début ( seul contrainte c'est qu'elle soit sous format **Heure:minutes** )

- Génération dynamique des champs des durées de chaque étapes. 

- Visualisation des progressions pour chaque équipement à l'aide d'un affichage graphique.

- Journalisation en temps réel des étapes réalisées ( Temps de début , Temps de fin , état de l'équipement après chaque minute ).



## **Prérequis**

Les bibliothèques utilisées sont ceux définis dans le fichier **requirements.txt** .

## **Utilisation**

1. Assurez-vous d'être dans le répertoire principal du projet, nommé **production_equipment_management**. Pour vérifier; exécutez la commande suivante :  

```bash
   ls
```

Vous devriez trouver tout les fichiers du répertoire qui sont les suivants :

    - production_manager.py    -> Code principal 
    - README.md                ->  Documentation 
    - requirements.txt         ->  Fichier des dépendances
    - pics_for_readme          ->  Répertoire contenant des images pour le README

2. Afin d'assurer la bonne execution du code dans votre machine, merci de bien vouloir installez les bibliothèques nécessaires en exécutant la commande suivante :

```bash
pip install -r requirements.txt 
```

3. Lancez l'application avec la commande suivante :

```bash
python production_manager.py
```

Une fois lancé, l'interface suivante s'affichera et vous permettra de renseigner les paramètres de simulation :

![alt text](pics_for_readme/step1.png)

4. Configurez les paramètres :

    - Nombre d'équipements

    - Nombre d'étapes

    - Heure de début (au format HH:MM)

5. Cliquez sur **"Configurer les durées"** pour saisir les durées de chaque étape.

6. Saisissez les durées pour chaque étapes et équipements comme suite :

![alt text](pics_for_readme/step2.png)

7. Pour lancer la simulation cliquez sur le bouton  **"Lancer la Simulation"**. La progression et les logs en temps réel des étapes seront afficher comme indique l'exemple ci-dessous :



 ![alt text](pics_for_readme/simulation.png)


## **Licence**

![alt text](pics_for_readme/D4g_logo.png)