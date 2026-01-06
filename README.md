
# Autonomous Drone Telemetry & Analytics Pipeline

A full-stack robotics project that demonstrates autonomous drone navigation using DroneKit, real-time telemetry logging, and post-flight data analysis using Pandas & Matplotlib.


## Project Overview

This project bridges the gap between Robotics Control and Data Science. It simulates a quadcopter performing a specific patrol mission (Square Pattern), capturing flight data sensors (GPS, Altitude, Heading) in real-time, and visualizing the flight performance metrics.

Key Features:
- Autonomous Navigation: Programmed logic to convert distances (meters) into GPS coordinates for precise "Guided" flight.
- Real-time Logging: Custom CSV logger capturing sensor data every second during flight.
- Data Visualization: Analytics script to reconstruct flight path (2D Map) and altitude profile.
- Compatibility Fix: Includes a custom patch to run legacy DroneKit on modern Python 3.10+ environments.


## Project Structure

- flight_scripts/: Python scripts for controlling the drone (Takeoff, Waypoint Navigation, RTL).

- analysis/: Scripts to read CSV logs and generate performance graphs.

- logs/: Storage for telemetry data (.csv).
## Result & Visualization

1. GPS Flight Path (Top-Down View)

2. Altitude Profile
## Installation & Setup


Prerequisites
- Python 3.10 or newer
- Mission Planner (Optional, for visual simulation)

1. Install Dependencies

 ```pip install -r requirements.txt```

2. The Python 3.10 Patch (Crucial)
DroneKit uses a deprecated collections attribute. The script includes a hotfix at the header:

```python
import collections
import collections.abc
collections.MutableMapping = collections.abc.MutableMapping
```

How to Run
1. Start the Simulator (SITL) If you don't use Mission Planner, run this in a separate terminal:

```python
dronekit-sitl copter --home=-6.914744,107.609810,0,180 --out=udp:127.0.0.1:14550
```

2. Run the Mission Execute the flight script. The drone will takeoff, fly a square pattern, and land.
```
python flight_scripts/mission.py
```
Analyze the Data After the drone lands, a flight_log.csv will be generated. Run the analysis:
```
python analysis/visualize_log.py
```