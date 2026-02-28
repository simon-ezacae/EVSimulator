# 🚗 Simulateur de Trajet pour Véhicule Électrique (EV)

Ce projet Python fournit une suite d'outils pour simuler et optimiser des trajets en véhicule électrique. Il permet de comparer l'efficacité temporelle en fonction de la vitesse, d'exporter les données de simulation et d'optimiser un itinéraire via l'API Google Maps.

## 🛠️ Outils Inclus

1.  **`EVSimulator.py`**: Un simulateur en ligne de commande pour comparer les temps de trajet à différentes vitesses.
2.  **`EVDataExporter.py`**: Une classe qui calcule et exporte des données de simulation détaillées au format JSON.
3.  **`EVRouteOptimizer.py`**: Un outil pour récupérer un itinéraire via Google Maps et calculer le temps de trajet optimal en tenant compte des recharges.

---

## 🚀 Démarrage Rapide

### Prérequis

Assurez-vous d'avoir Python 3.x. Installez les dépendances nécessaires :

```bash
pip install matplotlib numpy requests
```

### Utilisation

#### Simulation de Trajet

Le script principal `EVSimulator.py` vous permet de générer des simulations et un graphique comparatif.

```bash
python EVSimulator.py --distance 1000 --plot
```

**Arguments disponibles :**

*   `--distance`: Distance totale du trajet en km (défaut: 800).
*   `--plot`: Affiche un graphique comparant les temps de trajet et de charge.
*   `--battery`: Capacité de la batterie en kWh (défaut: 77).
*   `--c110`: Consommation à 110 km/h en kWh/100km (défaut: 19).
*   `--c130`: Consommation à 130 km/h en kWh/100km (défaut: 23).
*   `--p_max`: Puissance de charge maximale en kW (défaut: 104).
*   `--p_min`: Puissance de charge minimale en kW (défaut: 50).

Le script génère automatiquement un fichier `simulation_trajet.json` avec les données détaillées.

---

## 🧠 Logique et Paramètres

Le simulateur utilise un modèle configurable basé sur les paramètres par défaut suivants :

-   **Véhicule :** Batterie de **77 kWh**.
-   **Consommations de référence :**
    -   19 kWh/100km à 110 km/h.
    -   23 kWh/100km à 130 km/h.
-   **Courbe de Charge :**
    -   Puissance de **104 kW** (entre 20% et 70%).
    -   Puissance de **50 kW** (entre 70% et 80%).
    -   La puissance moyenne est calculée pour la plage de recharge 20-80%.
-   **Stratégie de voyage :**
    -   Départ à 100% de batterie.
    -   Premier arrêt lorsque la batterie atteint 20%.
    -   Recharges suivantes effectuées de 20% à 80%.

🚀 Utilisation du script

Le script est conçu comme un outil en ligne de commande (CLI).

**1. Génération des données JSON (par défaut)**

Pour générer une simulation de 800 km et exporter les résultats dans simulation.json :Bashpython ev_simulator.py --distance 800

**2. Génération avec Graphique Matplotlib**

Pour ouvrir la fenêtre de visualisation des courbes de temps total et de temps de charge :Bashpython ev_simulator.py --distance 800 --plot

**3. Arguments disponibles**

|Argument|Description|Défaut|
|--distance|Distance totale du trajet en kilomètres|800|
|--plot|Flag pour afficher le graphique comparatif|False|

📂 Structure du fichier de sortie (JSON)

Le fichier simulation.json produit contient :

-   **metadata** : Rappel des paramètres de la simulation (Batterie, Puissance moyenne).
-   **simulations** : Liste d'objets incluant pour chaque vitesse :
    - temps_total_h : Durée cumulée (conduite + recharge).
    - temps_charge_h : Temps total passé aux bornes.
- nombre_arrets : Estimation du nombre de sessions de charge (20-80%).

---

## Licence

Ce projet est libre d'utilisation pour toute analyse d'efficience énergétique.
