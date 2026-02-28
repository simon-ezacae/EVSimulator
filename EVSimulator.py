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
        # Puissance moyenne (20-70% à 104kW, 70-80% à 50kW)
        self.avg_p = (p_max * (5/6)) + (p_min * (1/6))
        self.slope = (self.c130_km - self.c110_km) / (130 - 110)

    def calculate_metrics(self, distance, speed):
        conso_km = self.c110_km + (speed - 110) * self.slope
        energy_total = distance * conso_km
        t_drive = distance / speed

        energy_start = self.battery * 0.8 # 100% -> 20%
        if energy_total <= energy_start:
            t_charge = 0
            stops = 0
        else:
            energy_to_charge = energy_total - energy_start
            t_charge = energy_to_charge / self.avg_p
            stops = math.ceil(energy_to_charge / (self.battery * 0.6))

        return t_drive, t_charge, conso_km * 100, stops

    def show_plot(self, distance):
        dist_range = np.linspace(50, distance + 200, 100)
        plt.figure(figsize=(12, 8))

        for v, col in [(110, 'green'), (130, 'red')]:
            # Calculer les métriques une seule fois
            metrics = [self.calculate_metrics(d, v) for d in dist_range]
            # Séparer le temps total et le temps de charge
            totals = [m[0] + m[1] for m in metrics]
            t_charges = [m[1] for m in metrics]

            # Tracer le temps total
            plt.plot(dist_range, totals, label=f"Temps total à {v} km/h", color=col, lw=2)
            # Tracer le temps de charge en pointillé
            plt.plot(dist_range, t_charges, label=f"Temps de charge à {v} km/h", color=col, linestyle='--')


        plt.title(f"Temps de trajet (Batterie {self.battery}kWh | Charge {self.avg_p:.1f}kW)")
        plt.xlabel("Distance (km)")
        plt.ylabel("Temps (h)")
        plt.legend()
        plt.grid(True, which='both', linestyle='--', linewidth=0.5)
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
