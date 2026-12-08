import csv
import numpy as np
import matplotlib.pyplot as plt


def generate_sample_data(filename="flight_data.csv"):
    np.random.seed(42)  # Fixed seed for reproducible results
    time_s = np.arange(0, 120, 1)  # 120-second flight

    altitude_m = np.concatenate([
        np.linspace(0, 100, 30),                           # Climb phase
        np.full(60, 100) + np.random.normal(0, 1.5, 60),   # Cruise phase
        np.linspace(100, 0, 30)                            # Descent phase
    ])
    # Simulate sudden altitude drop anomaly at t=55s
    altitude_m[55:58] -= 18

    speed_ms = np.clip(np.random.normal(18, 1.2, 120), 0, 30)
    battery_v = np.linspace(12.6, 10.6, 120)  # 3S LiPo discharge curve

    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Time_s", "Altitude_m", "Speed_ms", "Battery_V"])
        for t, alt, spd, bat in zip(time_s, altitude_m, speed_ms, battery_v):
            writer.writerow([t, round(alt, 2), round(spd, 2), round(bat, 2)])


def analyze_telemetry(filename="flight_data.csv"):
    time_s, altitude_m, speed_ms, battery_v = [], [], [], []

    with open(filename, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            time_s.append(float(row["Time_s"]))
            altitude_m.append(float(row["Altitude_m"]))
            speed_ms.append(float(row["Speed_ms"]))
            battery_v.append(float(row["Battery_V"]))

    # Anomaly detection
    low_battery_timestamps = [t for t, b in zip(time_s, battery_v) if b < 11.1]
    sudden_drop_timestamps = [
        time_s[i] for i in range(1, len(altitude_m))
        if (altitude_m[i - 1] - altitude_m[i]) > 10
    ]

    print(f"Max Altitude: {max(altitude_m):.2f} m")
    print(f"Average Speed: {np.mean(speed_ms):.2f} m/s")
    if low_battery_timestamps:
        print(f"[WARNING] Critical battery (<11.1V) detected at t={low_battery_timestamps[0]}s")
    if sudden_drop_timestamps:
        print(f"[WARNING] Sudden altitude drop detected at: {sudden_drop_timestamps}s")

    # Plotting results
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

    ax1.plot(time_s, altitude_m, label="Altitude (m)", color="blue")
    for idx, t in enumerate(sudden_drop_timestamps):
        label = "Altitude Anomaly" if idx == 0 else None
        ax1.axvline(t, color="red", linestyle="--", label=label)
    ax1.set_ylabel("Altitude (m)")
    ax1.set_title("UAV Flight Telemetry Analysis")
    ax1.legend()
    ax1.grid(True)

    ax2.plot(time_s, battery_v, label="Battery (V)", color="green")
    ax2.axhline(11.1, color="orange", linestyle="--", label="Critical Threshold (11.1V)")
    ax2.set_xlabel("Time (s)")
    ax2.set_ylabel("Voltage (V)")
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig("telemetry_plot.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    generate_sample_data()
    analyze_telemetry()
