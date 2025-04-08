# Partie 1 : Import des librairies nécessaires

import tkinter as tk # TK pour les IHM 
from tkinter import messagebox # Import de messagebox pour les messages d'erreur ( une heure de début invalide par exemple)
from datetime import datetime, timedelta # Import de datetime pour la gestion du temps de la simulation 
import ttkbootstrap as ttkb # Import de ttkbootstrap pour rendre l'IHM plus jolie

class ProductionSimulatorApp:
    def __init__(self, root):
        """
        Cette fonction initialise la feneêtre principale de l'IHM.
        
        """
        self.root = root
        self.root.title("Simulation de Cycle de Production") # Titre de la fenêtre
        self.root.geometry("1000x800") # Taille de la fenêtre
        self.style = ttkb.Style("cosmo")  # Appli du thème cosmo à l'IHM

        self.setup_ui() # Appel de la fonction setup_ui pour configurer l'IHM

    def setup_ui(self):
        """
        Cette fonction configure l'IHM  pour la conf des paramètres d'entrés.
        
        """
        title_label = ttkb.Label(
            self.root,
            text="Simulation de Cycle de Production", # Titre de l'IHM
            font=("Arial", 28, "bold"), # style de la police 
            bootstyle="primary", # Couleur de fond
        )
        title_label.pack(pady=20) # Espacement entre le titre et le reste de l'IHM ( y acxis )


        # Create cadre pour la conf des paramètres        
        config_frame = ttkb.Frame(self.root)
        config_frame.pack(pady=10) # Espacement entre le cadre et le titre ( y axis )


        # Création des champs pour rentrer le nombre d'equipements         
        ttkb.Label(
            config_frame,
            text="Nombre d'équipements :",
            font=("Arial", 14) # style de la police 
        ).grid(row=0, column=0, padx=10, pady=5, sticky="w") # Positionnement du Label Nombre d'équipements
        
        self.num_equipments_entry = ttkb.Entry(config_frame, width=10) # Création du champ de saisie pour le nombre d'équipements
        self.num_equipments_entry.grid(row=0, column=1, padx=10, pady=5) # Positionnement du champ de saisie dans le cadre


        # Création des champs pour rentrer le nombre d'étapes         
        ttkb.Label(
            config_frame,
            text="Nombre d'étapes :",
            font=("Arial", 14) # style de la police 
        ).grid(row=1, column=0, padx=10, pady=5, sticky="w") # Positionnement du label Nombre d'étapes 
        
        self.num_steps_entry = ttkb.Entry(config_frame, width=10)  # Création du champ de saisie pour le nombre d'étapes
        self.num_steps_entry.grid(row=1, column=1, padx=10, pady=5) # Positionnement du champ de saisie dans le cadre


        # Création des champs pour rentrer le nombre d'étapes         
        ttkb.Label(
            config_frame,
            text="Heure de début (HH:MM) :",
            font=("Arial", 14)  # style de la police
        ).grid(row=2, column=0, padx=10, pady=5, sticky="w") # Positionnement du label Heure de début
        
        self.start_time_entry = ttkb.Entry(config_frame, width=10) # Création du champ de saisie pour l'heures de depart 
        self.start_time_entry.grid(row=2, column=1, padx=10, pady=5) # Positionnement du champ de saisie dans le cadre 


        # Bouton pour générer les Input de durée des étapes
        generate_button = ttkb.Button(
            self.root,
            text="Configurer les durées", # Texte du bouton
            command=self.generate_duration_entries, # Appel de la fonction generate_duration_entries lors du clic sur le bouton 
            bootstyle="success"   # Couleur du bouton après le clic
        )

        generate_button.pack(pady=10) # Positionnement du bouton dans l'IHM 

        
        # Ajout d'un Cadre scrollable pour la configuration des durée des étapes comme ca on peut avoir i nombre d'etapes et j nombre d'equipements
        self.scrollable_frame = ttkb.Frame(self.root) # Création du cadre qui contient ma zone scrollable
        self.scrollable_frame.pack(fill="both", expand=True, pady=20) # zone scrollable  sur x et y avec un espacement + possibilité d'expansion

        # Style de la zone scorllable
        self.canvas = tk.Canvas(self.scrollable_frame, bg="#f9f9f9") # Fond gris pour la zone scrollable 
        self.scrollable_duration_frame = ttkb.Frame(self.canvas) # création du cadre pour le contenu de la zone scrollable
        self.scrollbar = ttkb.Scrollbar(
            self.scrollable_frame,
            orient="vertical", # Orientation de la barre de défilement  
            command=self.canvas.yview # schro du defillement sur l'axe y
        )
        self.canvas.configure(yscrollcommand=self.scrollbar.set) # Synchronisation entre le canvas et la scrollbar

        self.scrollbar.pack(side="right", fill="y") # Placement de la scrollbar  droite
        self.canvas.pack(side="left", fill="both", expand=True)  # Placement du canvas gauche pour afficher le contenu défilable
        self.canvas.create_window((0, 0), window=self.scrollable_duration_frame, anchor="nw") # Création d'une fenêtre dans le canvas pour accueillir le cadre défilable
        # Ajustement auto de la région défilable en fonction du contenu
        self.scrollable_duration_frame.bind(
            "<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        # Référence au cadre défilable pour  ajouter des champs dynamiqquement 
        self.duration_frame = self.scrollable_duration_frame

        # Bouton pour démarrer la simulation
        self.start_button = ttkb.Button(
            self.root,
            text="Lancer la Simulation", # txt sur le bouton
            command=self.start_simulation, # Call la fonction start_simulation lors du clic sur le bouton
            state=tk.DISABLED, # Bouton disabled initialement
            bootstyle="info" # Style du bouton 
        )
        self.start_button.pack(pady=20) # Positionnement du bouton dans l'IHM 

    def generate_duration_entries(self):
        """
        Génère les champs d'entrée pour la durée des étapes de chaque équipement.
        
        """

        # Supprime tous les widgets existants dans le cadre des durées 
        for widget in self.duration_frame.winfo_children():
            widget.destroy()

        try:
            # Récupération des valeurs saisies pour le nombre d'équipements et d'étapes 
            num_equipments = int(self.num_equipments_entry.get()) # get number des équipements
            num_steps = int(self.num_steps_entry.get()) # get number des étapes
        
        except ValueError:
            self.show_message("Veuillez entrer des valeurs valides pour les équipements et les étapes.") # Call fonction show_message pour afficher un message d'erreur
            return # arrette la fct generate_duration_entries

        #  Initialisation d'une liste pour stocker les champs d'entrée pour chaque équipement et chaque étape
        self.duration_entries = []
        
        # Création d'une etiquette  pour rentrer la durée de  chaque étapes  
        ttkb.Label(
            self.duration_frame,
            text="Durées des étapes (en minutes) :",
            font=("Arial", 16, "bold"), # Police et style
            bootstyle="secondary", 
        ).pack(pady=10) # Positionnement du bouton dans l'IHM 

        # Génération des champs d'entrée pour les durées des étapes de chaque équipement
        for i in range(num_equipments):
            # Ajout d'une étiquette pour chaque équipement
            equipment_label = ttkb.Label(
                self.duration_frame,
                text=f"Équipement {i+1} :", # Texte de l'étiquette 
                font=("Arial", 14, "bold") # Police et style
            )

            equipment_label.pack() # Place l'étiquette dans le cadre des durées

            step_entries = [] # Liste pour stocker les durées de l'équipement i 
            
            # Génération des champs d'entrée pour chaque étape de l'équipement i
            for j in range(num_steps):
                # Création un cadre pour contenir l'entrée de la durée de l'étape
                step_frame = ttkb.Frame(self.duration_frame)
                step_frame.pack(pady=5) # Positionnement du cadre dans le cadre des durées
                ttkb.Label(step_frame, text=f"Étape {j+1} :", font=("Arial", 12)).pack(
                    side=tk.LEFT, padx=10
                )
                # Ajout d"étiquette pour chaque étape 
                entry = ttkb.Entry(step_frame, width=10) # Champs de saisie
                entry.pack(side=tk.LEFT)  # Place l'enrée dans le Left du cadre 
                step_entries.append(entry) # Add durée à la liste step_entries
            
            self.duration_entries.append(step_entries) # Ajout les infos de cette equipement à la liste duration_entries

        # Forcer la mise à jour du canvas pour le défilement
        self.canvas.update_idletasks()
        
        # Activer le bouton de démarrage de la simulation start_button
        self.start_button.config(state=tk.NORMAL)

    def start_simulation(self):
        """
        Démarre la simulation en fonction des datas entrées par l'utilisateur .
        
        """
        
        try:
            # Lecture des durées à partir des données inputs 
            equipment_durations = [
                [int(entry.get()) for entry in step_entries]  # Convertit chaque durée saisie en entier
                for step_entries in self.duration_entries # Parcourt toutes les étapes pour chaque équipement
            ]

            # Récupère l'heure de début saisie par l'utilisateur
            start_time = self.start_time_entry.get()
            
            # Convertit l'heure de début en un objet datetime pour faciliter les calculs temporels
            self.time = datetime.strptime(start_time, "%H:%M")
        
        except ValueError:
            # Call function show_message pour afficher un message d'erreur si les datas entrées ne sont pas valides
            self.show_message("Veuillez entrer des valeurs valides (durées en minutes et heure de début au format HH:MM).") 
            return # Arrete la fonction start_simulation

        # Si aucune erreur, call function create_visual_window
        self.create_visual_window(equipment_durations)

    def create_visual_window(self, equipment_durations):
        """
        Crée une nouvelle fenêtre pour afficher la simulation visuellement.
        
        """
        # Création d'une nouvelle fenêtre indépendante de la fenêtre principale
        self.visual_window = tk.Toplevel(self.root)
        
        self.visual_window.title("Visualisation de la Simulation") # TRitre de la fenêtre 
        self.visual_window.geometry("1000x800") # Taille de la fenêtre
        self.visual_window.configure(bg="#f9f9f9") # Couleur de fond de la fenêtre

        # Add canvas pour afficher la simulation visuelle
        self.canvas = tk.Canvas(
            self.visual_window, # Canva appartient a la fenêtre visual_window
            width=900, # ²  Largeur du canva
            height=400, # Hauteur du canva 
            bg="#f9f9f9", # Couleur de fond du canva
            bd=2, # Bordure du canva
            relief="sunken" # Style de la bordure
        )
        
        self.canvas.pack(pady=20) # Positionnement du canva dans la fenêtre 

        # Add cadre pour afficher le log des étapes
        self.log_frame = ttkb.Frame(self.visual_window) # Log appartient a la fenêtre visual_window
        self.log_frame.pack(pady=20) # Positionnement du log dans la fenêtre
        
        # Add label pour le log des étapes 
        ttkb.Label(
            self.log_frame, # Appartient au cadre log_frame
            text="Journal des étapes :", # Texte du label
            font=("Arial", 14, "bold"), # Police et style
            bootstyle="info", # style du log 
        ).pack(anchor="w") # Positionnement du label dans le log 

        # Zone de texte pour afficher les journaux des étapes
        self.log_text = tk.Text(
            self.log_frame, # Appartient au cadre log_frame
            width=110, # Largeur du texte
            height=15, # Hauteur du texte
            state="disabled", # Zone non modifiable
            bg="#ffffff", # Couleur de fond 
            fg="#2c3e50", # Couleur du texte  
            font=("Arial", 10) # Police et style
        )

        self.log_text.pack() # Add zone de texte au cadre 

        # Si tout se passe bien call function simulate_cycle
        self.simulate_cycle(equipment_durations)

    def simulate_cycle(self, equipment_durations):
        """
        Simule le cycle de production et initialise les variables nécessaires.
        """
        num_equipments = len(equipment_durations)
        num_steps = len(equipment_durations[0])
        self.equipment_states = ["Attente"] * num_equipments
        self.current_step = [0] * num_equipments
        self.step_end_times = [self.time] * num_equipments
        self.step_logs = [[] for _ in range(num_equipments)]
        self.bar_width = 700 // num_equipments
        self.bar_height = 30
        self.num_equipments = num_equipments
        self.num_steps = num_steps
        self.equipment_durations = equipment_durations
        self.update_cycle()  # Lance la simulation


    def update_cycle(self):
        """
        Met à jour l'affichage de la simulation à chaque étape en actualisant les états
        des équipements et les affichages graphiques.
        """
        self.canvas.delete("all")  # Réinitialise le canvas pour redessiner les barres.
        max_active_per_step = 2  # Limite à 2 équipements actifs par étape.
        active_steps = [[] for _ in range(self.num_steps)]  # Suivi des équipements actifs.

        for i in range(self.num_equipments):
            current_step = self.current_step[i]
            if current_step < self.num_steps:
                # Gestion des équipements en attente
                if self.equipment_states[i] == "Attente" and len(active_steps[current_step]) < max_active_per_step:
                    self.equipment_states[i] = f"Étape {current_step + 1}"
                    self.step_end_times[i] = self.time + timedelta(minutes=self.equipment_durations[i][current_step])
                    active_steps[current_step].append(i)

                # Gestion des équipements en cours
                elif self.equipment_states[i] == f"Étape {current_step + 1}":
                    if self.time >= self.step_end_times[i]:  # Étape terminée.
                        start_time = self.step_end_times[i] - timedelta(minutes=self.equipment_durations[i][current_step])
                        self.step_logs[i].append((
                            current_step + 1,
                            start_time.strftime("%H:%M"),
                            self.step_end_times[i].strftime("%H:%M"),
                        ))
                        self.current_step[i] += 1  # Passe à l'étape suivante.
                        if self.current_step[i] < self.num_steps:
                            self.equipment_states[i] = "Attente"
                        else:
                            self.equipment_states[i] = "Terminé"
                    else:
                        active_steps[current_step].append(i)

            # Mise à jour graphique
            progress = (self.current_step[i] / self.num_steps) * 100
            x1, y1 = 50, i * 50 + 50
            x2 = x1 + (progress * 7)
            y2 = y1 + self.bar_height
            color = "#4caf50" if self.equipment_states[i] == "Terminé" else "#3498db"
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")
            self.canvas.create_text(
                x1 + 350,
                y1 + 15,
                text=f"Équipement {i + 1}: {self.equipment_states[i]}",
                font=("Arial", 10),
                fill="#2c3e50",
            )

        # Incrément du temps
        self.time += timedelta(minutes=1)
        self.update_log()

        # Vérifiez si tous les équipements ont terminé
        if any(step < self.num_steps for step in self.current_step):
            self.visual_window.after(500, self.update_cycle)  # Continue la simulation.
        else:
            self.final_update()


    def update_log(self):
        """
        Met à jour le journal des étapes dans l'IHM.
        """
        self.log_text.config(state="normal")  # Active la zone de texte pour modification
        log_content = f"Heure : {self.time.strftime('%H:%M')}\n"

        for i in range(self.num_equipments):
            current_log = f"  Équipement {i + 1}:\n"
            current_log += f"    État: {self.equipment_states[i]}\n"
            current_log += f"    Étape: {self.current_step[i] + 1 if self.current_step[i] < self.num_steps else 'Terminé'}\n"

            # Gestion des informations de début et fin
            if self.equipment_states[i].startswith("Étape"):
                # Si une étape est en cours, afficher les heures prévues
                start_time = self.step_end_times[i] - timedelta(minutes=self.equipment_durations[i][self.current_step[i]])
                current_log += f"    Démarrée à: {start_time.strftime('%H:%M')}\n"
                current_log += f"    Terminée à: {self.step_end_times[i].strftime('%H:%M')}\n"
            elif self.equipment_states[i] == "Attente":
                # Si l'équipement est en attente, aucune heure n'est enregistrée
                current_log += f"    Démarrée à: N/A\n"
                current_log += f"    Terminée à: N/A\n"
            elif self.equipment_states[i] == "Terminé":
                # Si l'équipement est terminé, afficher les heures de la dernière étape
                last_step = self.step_logs[i][-1]
                current_log += f"    Démarrée à: {last_step[1]}\n"
                current_log += f"    Terminée à: {last_step[2]}\n"

            log_content += current_log  # Ajout des informations spécifiques à cet équipement
        log_content += "\n"  # Séparation entre les logs

        # Ajout des nouvelles informations au journal
        self.log_text.insert("end", log_content)
        self.log_text.see("end")  # Défilement automatique vers la fin
        self.log_text.config(state="disabled")  # Désactive pour éviter les modifications manuelles

    def final_update(self):
        """
        Effectue une mise à jour finale pour s'assurer que tout est marqué comme terminé.
        """
        for i in range(self.num_equipments):
            x1 = 50
            y1 = i * 50 + 50
            x2 = x1 + 700
            y2 = y1 + self.bar_height
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="#4caf50", outline="")
            self.canvas.create_text(
                x1 + 350,
                y1 + 15,
                text=f"Équipement {i + 1}: {self.step_logs[i][-1][2]} - Terminé",
                font=("Arial", 10),
                fill="#2c3e50",
            )

        # Mise à jour du log
        self.log_text.config(state="normal")
        self.log_text.insert("end", "Simulation terminée.\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")


    def show_message(self, message):
        """
        Cette fonction est utiliser dans d'autre fonction de la classe pour afficher  un message d'erreur.
        
        """
        messagebox.showerror("Erreur", message)


if __name__ == "__main__":
    
    # Create principale fenetre de l'IHM 
    root = ttkb.Window(themename="cosmo")
    
    # Call de la classe ProductionSimulatorApp pour lancer l'IHM et faire la simulation 
    app = ProductionSimulatorApp(root)
    
    # Active les interactions tk 
    root.mainloop()
