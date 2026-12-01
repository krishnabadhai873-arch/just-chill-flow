import math

def main():
    print("===== Just Chill Flow: Duct Size Calculator =====")
    print("Find the circular duct diameter needed for a target airflow.\n")

    unit = input("Airflow unit (1 = m³/hour, 2 = CFM): ").strip()
    if unit not in ("1", "2"):
        print("Please choose 1 or 2.")
        return

    try:
        airflow = float(input("Enter target airflow: "))
        velocity = float(input("Enter design air velocity (m/s): "))
    except ValueError:
        print("Please enter numbers only.")
        return

    if airflow <= 0 or velocity <= 0:
        print("Airflow and velocity must both be greater than zero.")
        return

    # Convert the entered airflow to cubic meters per second.
    airflow_m3_s = airflow / 3600 if unit == "1" else airflow / 2118.88

    # Q = A × v, and A = π × (D / 2)².
    area = airflow_m3_s / velocity
    diameter_m = math.sqrt((4 * area) / math.pi)

    print("\n===== Estimated Results =====")
    print(f"Required duct area: {area:.4f} m²")
    print(f"Calculated diameter: {diameter_m:.3f} m")
    print(f"Calculated diameter: {diameter_m * 1000:.0f} mm")
    print(f"Calculated diameter: {diameter_m * 39.3701:.2f} inches")
    print(f"Airflow: {airflow_m3_s:.4f} m³/s")
    print(f"Airflow: {airflow_m3_s * 3600:.2f} m³/hour")
    print(f"Airflow: {airflow_m3_s * 2118.88:.2f} CFM")
    print("\nNote: This is an estimate. Check pressure loss, noise, fittings, and local design requirements.")

if __name__ == "__main__":
    main()
