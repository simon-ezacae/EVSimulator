import json
import math
import os

class EVDataExporter:
    def __init__(self, battery=77, c110=19, c130=23, p_max=104, p_min=50):
        self.battery = battery
        self.c110_km = c110 / 100
        self.c130_km = c130 / 100
        # Puissance moyenne (104kW de 20 à 70%, 50kW de 70 à 80%)
        self.avg_p = (p_max * (5/6)) + (p_min * (1/6))
        self.slope = (self.c130_km - self.c110_km) / (130 - 110)

    def calculate_for_distance(self, distance):
        vitesse_points = [100, 110, 120, 130]
        results = []

        for v in vitesse_points:
            conso_km = self.c110_km + (v - 110) * self.slope
            energy_total = distance * conso_km
            t_drive = distance / v

            # Strategie 20-80% : premier segment de 80%, recharges de 60%
            energy_start = self.battery * 0.8

            if energy_total <= energy_start:
                t_charge = 0
                stops = 0
            else:
                energy_to_charge = energy_total - energy_start
                t_charge = energy_to_charge / self.avg_p
                stops = math.ceil(energy_to_charge / (self.battery * 0.6))

            results.append({
                "vitesse_kmh": v,
                "consommation_100km": round(conso_km * 100, 2),
                "temps_conduite_h": round(t_drive, 2),
                "temps_charge_h": round(t_charge, 2),
                "temps_total_h": round(t_drive + t_charge, 2),
                "nombre_arrets": stops
            })

        return {
            "metadata": {
                "distance_totale_km": distance,
                "capacite_batterie_kwh": self.battery,
                "puissance_charge_moyenne_kw": round(self.avg_p, 1),
                "strategie_recharge": "20% - 80%",
                "unites": {"temps": "heures", "distance": "km", "energie": "kWh"}
            },
            "simulations": results
        }

    def export_to_json(self, distance, filename="simulation_trajet.json"):
        data = self.calculate_for_distance(distance)
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"✅ Exportation réussie dans le fichier : {os.path.abspath(filename)}")

# --- EXECUTION ---
if __name__ == "__main__":
    exporter = EVDataExporter()
    exporter.export_to_json(distance=800)
