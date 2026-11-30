import math

print("===== Airflow Calculator =====")

diameter = float(input("Enter pipe diameter (meters): "))
velocity = float(input("Enter air velocity (m/s): "))

if diameter <= 0 or velocity < 0:
    print("Diameter must be positive and velocity cannot be negative.")
else:
    # Area of a circular pipe: A = pi * r^2
    radius = diameter / 2
    area = math.pi * radius ** 2

    # Airflow: Q = area * velocity
    airflow_m3_s = area * velocity
    airflow_m3_hour = airflow_m3_s * 3600
    airflow_cfm = airflow_m3_s * 2118.88

    print("\n===== Results =====")
    print(f"Pipe area: {area:.4f} m²")
    print(f"Airflow: {airflow_m3_s:.4f} m³/s")
    print(f"Airflow: {airflow_m3_hour:.2f} m³/hour")
    print(f"Airflow: {airflow_cfm:.2f} CFM")
