import numpy as np
import matplotlib.pyplot as plt

class EVRouteOptimizer:
    def __init__(self, battery_cap=77, conso_110=19, conso_130=23):
        self.battery_cap = battery_cap
        # Puissance moyenne calculée : (104kW * 50/60) + (50kW * 10/60) = 95 kW
        self.avg_charging_power = 95.0
        self.c110 = conso_110 / 100
        self.c130 = conso_130 / 100
        self.slope = (self.c130 - self.c110) / (130 - 110)

    def get_total_time(self, distance, speed):
        conso_km = self.c110 + (speed - 110) * self.slope
        driving_time = distance / speed
        total_energy = distance * conso_km

        # Premier segment (100% -> 20%)
        energy_start = self.battery_cap * 0.8

        if total_energy <= energy_start:
            charge_time = 0
        else:
            energy_to_charge = total_energy - energy_start
            charge_time = energy_to_charge / self.avg_charging_power

        return driving_time + charge_time

    def find_best_speed(self, distance):
        speeds = np.linspace(90, 140, 51)  # On teste par palier de 1 km/h
        times = [self.get_total_time(distance, s) for s in speeds]

        best_idx = np.argmin(times)
        best_speed = speeds[best_idx]
        best_time = times[best_idx]

        return best_speed, best_time

# --- TEST D'OPTIMISATION ---
optimizer = EVRouteOptimizer()
dist = 800  # km
v_opti, t_min = optimizer.find_best_speed(dist)

print(f"--- ANALYSE POUR {dist} KM ---")
print(f"Vitesse optimale : {v_opti:.0f} km/h")
print(f"Temps de trajet minimum : {int(t_min)}h {int((t_min%1)*60)}min")
