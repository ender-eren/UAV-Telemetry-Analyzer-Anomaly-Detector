# UAV Avionics & Flight Data Analysis Projects

This repository contains foundational avionics and flight data processing projects developed in **Python** and **MATLAB**, focusing on UAV telemetry anomaly detection and barometric sensor noise filtering.

---

## 1. UAV Telemetry Analyzer & Anomaly Detector (Python)

A Python-based telemetry analysis tool that processes UAV flight logs (`CSV`) to visualize altitude and battery voltage profiles over time. It automatically detects critical flight anomalies—such as sudden altitude drops and low battery voltage thresholds (`< 11.1V`)—and exports annotated plots for post-flight evaluation.

### Requirements
* Python 3.8 or higher
* `numpy`
* `matplotlib`

### Output
• Generates a synthetic flight log (flight_data.csv).
• Prints flight statistics (maximum altitude, average speed) and anomaly warnings to the console.
• Saves an annotated plot as telemetry_plot.png.

### Author
Ender Eren
Electrical and Electronics Engineering Student, Koç University

   
