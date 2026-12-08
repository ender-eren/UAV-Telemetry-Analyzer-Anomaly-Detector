# UAV Avionics & Flight Data Analysis Projects

This repository contains foundational avionics and flight data processing projects developed in **Python** and **MATLAB**, focusing on UAV telemetry anomaly detection and barometric sensor noise filtering.

---

## 1. UAV Telemetry Analyzer & Anomaly Detector (Python)

A Python-based telemetry analysis tool that processes UAV flight logs (`CSV`) to visualize altitude and battery voltage profiles over time. It automatically detects critical flight anomalies—such as sudden altitude drops and low battery voltage thresholds (`< 11.1V`)—and exports annotated plots for post-flight evaluation.

### Features
* Synthetic UAV flight log generation (`CSV`) with climb, cruise, and descent phases.
* Automated detection of sudden altitude drops (`> 10 m/s`) and low battery voltage (`< 11.1V`).
* High-resolution (`300 DPI`) annotated time-series plotting for post-flight inspection.

### Requirements
* Python 3.8 or higher
* `numpy`
* `matplotlib`

### Installation & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```
2. Install the required dependencies:
   ```bash
   pip install numpy matplotlib
   ```
3. Run the script:
   ```bash
   python uav_telemetry_analyzer.py
   ```

### Output
Running the script generates `flight_data.csv`, saves an annotated plot as `telemetry_plot.png`, and prints the following summary to the console:

```text
Max Altitude: 102.78 m
Average Speed: 17.96 m/s
[WARNING] Critical battery (<11.1V) detected at t=90.0s
[WARNING] Sudden altitude drop detected at: [55.0]s
```
