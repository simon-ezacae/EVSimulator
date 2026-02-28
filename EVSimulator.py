import math
import argparse
import matplotlib.pyplot as plt
import numpy as np
from EVDataExporter import EVDataExporter

class EVSimulatorCLI:
    def __init__(self, battery=77, c110=19, c130=23, p_max=104, p_min=50):
        self.battery = battery
        self.c110_km = c110 / 100
        self.c130_km = c130 / 100
        self.slope = (self.c130_km - self.c110_km) / (130 - 110)

    def _get_conso_km(self, speed):
        """Retourne la consommation en kWh/km pour une vitesse donnée."""
        return self.c110 + (speed - 110) * self.slope

    def _get_average_charging_power(self):
        """
        Simule une courbe de charge réaliste entre 20% et 80%.
        - 104 kW de 20% à 70% (soit 50% de la batterie)
        - 50 kW de 70% à 80% (soit 10% de la batterie)
        """
        # Calcul de la puissance moyenne sur la fenêtre de recharge (60% au total)
        poids_rapide = 50 / 60  # La phase à 104kW représente 5/6 de la recharge
        poids_lent = 10 / 60    # La phase à 50kW représente 1/6 de la recharge

        puissance_moyenne = (104 * poids_rapide) + (50 * poids_lent)
        return puissance_moyenne

    def calculate_metrics(self, distance, speed, avg_power):
        conso_km = self.c110_km + (speed - 110) * self.slope
        energy_total = distance * conso_km
        t_drive = distance / speed

        energy_start = self.battery * 0.8 # 100% -> 20%
        if energy_total <= energy_start:
            t_charge = 0
            stops = 0
        else:
            energy_to_charge = energy_total - energy_start
            t_charge = energy_to_charge / avg_power
            stops = math.ceil(energy_to_charge / (self.battery * 0.6))

        return t_drive, t_charge, conso_km * 100, stops

    def show_plot(self, distance):
        dist_range = np.linspace(50, distance + 200, 100)
        # On utilise maintenant la puissance moyenne calculée
        avg_power = self._get_average_charging_power()


        for v, col in [(110, 'green'), (130, 'red')]:
            # Correction:
            # 1. Calculer toutes les métriques pour chaque distance
            all_metrics = [self.calculate_metrics(d, v, avg_power) for d in dist_range]
            # 2. Séparer les temps de conduite (t_drives) et les temps de charge (t_charges)
            t_drives, t_charges, _, _ = zip(*all_metrics)
            # 3. Calculer le temps total en additionnant les deux listes
            totals = [drive + charge for drive, charge in zip(t_drives, t_charges)]

            # Tracer les courbes avec les variables correctes
            plt.plot(dist_range, totals, label=f"Temps Total ({v} km/h)", color=col, lw=2)
            plt.plot(dist_range, t_charges, label=f"Temps Charge seul ({v} km/h)", color=col, lw=2, linestyle='--')

        plt.title(f"Temps de trajet (Batterie {self.battery}kWh | Charge {avg_power:.1f}kW)")
        plt.xlabel("Distance (km)")
        plt.ylabel("Temps Total (h)")
        plt.legend()
        plt.grid(True, alpha=0.3)
        print("📊 Génération du graphique...")
        plt.show()

if __name__ == "__main__":
    # Configuration des arguments de la ligne de commande
    parser = argparse.ArgumentParser(description="Simulateur de trajet EV 77kWh / 104kW")
    parser.add_argument("--distance", type=int, default=800, help="Distance du trajet en km")
    parser.add_argument("--plot", action="store_true", help="Générer le graphique comparatif")
    parser.add_argument("--battery", type=int, default=77, help="Capacité de la batterie en kWh")
    parser.add_argument("--c110", type=int, default=19, help="Consommation à 110 km/h en Wh/km")
    parser.add_argument("--c130", type=int, default=23, help="Consommation à 130 km/h en Wh/km")
    parser.add_argument("--p_max", type=int, default=104, help="Puissance de charge maximale en kW")
    parser.add_argument("--p_min", type=int, default=50, help="Puissance de charge minimale en kW")

    args = parser.parse_args()

    # L'instance de EVSimulatorCLI est toujours nécessaire pour le graphique
    sim = EVSimulatorCLI(
        battery=args.battery,
        c110=args.c110,
        c130=args.c130,
        p_max=args.p_max,
        p_min=args.p_min
    )

    # Utiliser EVDataExporter pour générer le JSON
    exporter = EVDataExporter(
        battery=args.battery,
        c110=args.c110,
        c130=args.c130,
        p_max=args.p_max,
        p_min=args.p_min
    )
    exporter.export_to_json(args.distance)

    # Optionnel : Générer le graphique
    if args.plot:
        sim.show_plot(args.distance)
