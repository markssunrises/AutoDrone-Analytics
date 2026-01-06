# Main Header
import collections
import collections.abc
collections.MutableMapping = collections.abc.MutableMapping
import math
import csv
import time
from dronekit import connect, VehicleMode, LocationGlobalRelative

# [DATA SCIENCE] log file preparation
# Make a file name 'flight_log.csv'
# 'w' means write mode (overwrite if exists), and newline='' to avoid blank lines on Windows
print("Preparing log file...")
log_file = open('flight_log.csv', mode='w', newline='')
logger = csv.writer(log_file)

# Header row
logger.writerow(["Timestamp", "Lat", "Lon", "Alt", "Heading"])

print("Connecting to drone...")
vehicle = connect('127.0.0.1:14550', wait_ready=True)

# --- LOGGING FUNCTION ---
def log_data():
    # Capture current data at this moment
    now = time.time()
    lat = vehicle.location.global_relative_frame.lat
    lon = vehicle.location.global_relative_frame.lon
    alt = vehicle.location.global_relative_frame.alt
    head = vehicle.heading
    
    # Write to CSV
    logger.writerow([now, lat, lon, alt, head])

# * --- 1. Distance Calculation ---
# This function calculates the distance in meters between two LocationGlobalRelative objects
# Using Pythagorean theorem for small distances

def get_distance_metres(alocation1, alocation2):
    dlat = alocation2.lat - alocation1.lat
    dlong = alocation2.lon - alocation1.lon
    return math.sqrt((dlat*dlat) + (dlong*dlong)) * 1.113195e5


# * --- 2. Navigation ---
# converts "Move Forward X meters" to "Go to Y Coordinate"

def goto_position(dNorth, dEast):
    # 1. Take current location
    currentLocation = vehicle.location.global_relative_frame

    # 2. Calculate target location
    # Convert meters to degrees
    dLat = dNorth / 111319.5
    dLon = dEast / 111319.5

    targetLocation = LocationGlobalRelative(
        currentLocation.lat + dLat,
        currentLocation.lon + dLon,
        currentLocation.alt
    )

    # 3. Command the vehicle to go to target location
    print(f"move to: {dNorth}m to North, {dEast}m to East")
    vehicle.simple_goto(targetLocation)

    # 4. Monitor until we reach the target
    # Just like take off, we need to wait until we reach the target
    while True:
        log_data()  
        # calculate the remaining distance to target

        remaining_distance = get_distance_metres(
            vehicle.location.global_relative_frame, targetLocation)

        print(f" remaining distance: {remaining_distance:.1f} meter")

        # if we are within 1 meter of target, we are done

        if remaining_distance <= 1:

            print("Target reached")

            break

        time.sleep(1)


# --- ARM AND TAKEOFF ---
def arm_and_takeoff(aTargetAltitude):
    print("Pre-arm checks...")
    while not vehicle.is_armable:
        time.sleep(1)

    vehicle.mode = VehicleMode("GUIDED")
    vehicle.armed = True
    while not vehicle.armed:
        time.sleep(1)

    print("Takeoff...")
    time.sleep(2)
    vehicle.simple_takeoff(aTargetAltitude)

    while True:
        log_data()
        alt = vehicle.location.global_relative_frame.alt
        if alt >= aTargetAltitude * 0.95:
            print("Sudah di udara!")
            break
        time.sleep(1)

# ==========================================
# Mission Panel Control
# ==========================================


# 1. Arm and Takeoff to 10 meters
arm_and_takeoff(10)

print("--- Start a square patrol ---")

# 2. go to north 20 meter
#    (North=20, East=0)
goto_position(20, 0)
time.sleep(2)  # break in every corner

# 3. Move to EAST n meter
#!   (North=20, East=20) -> wrong example
#    Remember, goto_position use the current position as reference
goto_position(0, 20)
time.sleep(2)

# 4. Move to SOUTH n meter
#    (North=-20, East=0)
goto_position(-20, 0)
time.sleep(2)

# 5. Move to WEST n meter
#    (North=0, East=-20)
goto_position(0, -20)
time.sleep(2)

print("--- Patrol Finished ---")
print("Going back home (RTL)...")
vehicle.mode = VehicleMode("RTL")

# Wait for landing and disarming
while vehicle.armed:
    log_data()
    time.sleep(1)

log_file.close()
print("Mission accomplished. Data has been saved in 'flight_log.csv'")
vehicle.close()
