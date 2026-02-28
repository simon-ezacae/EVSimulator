# 🚗 Simulateur de Trajet pour Véhicule Électrique (EV)

Ce script Python permet de comparer l'efficacité temporelle d'un trajet en véhicule électrique en fonction de la vitesse (notamment 110 km/h vs 130 km/h) en intégrant des contraintes de recharge réalistes.

## 🧠 Logique et Paramètres (Le Prompt Global)

Le simulateur repose sur un modèle physique précis basé sur les spécifications suivantes :

- **Véhicule :** Batterie de **77 kWh**.
- **Consommations de référence :** - 19 kWh/100km à 110 km/h.
    - 23 kWh/100km à 130 km/h.
- **Courbe de Charge (Bornes 104 kW) :** - Puissance de **104 kW** entre 20% et 70% de batterie.
    - Puissance de **50 kW** entre 70% et 80% (chute de fin de charge).
    - Puissance moyenne pondérée sur la plage 20-80% : **~95 kW**.
- **Stratégie de voyage :** - Départ à 100%.
    - Premier arrêt à 20% de batterie.
    - Recharges suivantes effectuées strictement entre **20% et 80%** (zone de charge rapide).

---

## 🛠 Prérequis

Le script nécessite Python 3.x et les bibliothèques suivantes pour la partie graphique :

```bash
pip install matplotlib numpy
