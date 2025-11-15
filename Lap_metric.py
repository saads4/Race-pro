"""Race Data Analysis"""
import obd
import matplotlib.pyplot as plt
import time

connection = obd.OBD()

if not connection.is_connected():
    print("Failed to connect to OBD-II device!")
    exit()

commands = [
    obd.commands.RPM, 
    obd.commands.SPEED, 
    obd.commands.ENGINE_LOAD, 
    obd.commands.VOLTAGE,
    obd.commands.COOLANT_TEMP,
    obd.commands.THROTTLE_POS,
    obd.commands.FUEL_LEVEL,
    obd.commands.INTAKE_TEMP,
    obd.commands.MAF,
    obd.commands.FUEL_RATE
]

timestamps = []
rpm_values = []
speed_values = []
load_values = []
voltage_values = []
coolant_temp_values = []
throttle_pos_values = []
fuel_level_values = []
intake_temp_values = []
maf_values = []
fuel_rate_values = []

start_time = time.time()
while time.time() - start_time < 30:
    timestamps.append(time.time() - start_time)

    for cmd in commands:
        response = connection.query(cmd)
        if response.value is not None:
            if cmd == obd.commands.RPM:
                rpm_values.append(response.value.magnitude)
            elif cmd == obd.commands.SPEED:
                speed_values.append(response.value.magnitude)
            elif cmd == obd.commands.ENGINE_LOAD:
                load_values.append(response.value.magnitude)
            elif cmd == obd.commands.VOLTAGE:
                voltage_values.append(response.value.magnitude)
            elif cmd == obd.commands.COOLANT_TEMP:
                coolant_temp_values.append(response.value.magnitude)
            elif cmd == obd.commands.THROTTLE_POS:
                throttle_pos_values.append(response.value.magnitude)
            elif cmd == obd.commands.FUEL_LEVEL:
                fuel_level_values.append(response.value.magnitude)
            elif cmd == obd.commands.INTAKE_TEMP:
                intake_temp_values.append(response.value.magnitude)
            elif cmd == obd.commands.MAF:
                maf_values.append(response.value.magnitude)
            elif cmd == obd.commands.FUEL_RATE:
                fuel_rate_values.append(response.value.magnitude)
        else:
            print(f"Failed to get response for {cmd}")

    time.sleep(1)

plt.figure(figsize=(12, 10))

plt.subplot(4, 3, 1)
plt.plot(timestamps, rpm_values, label="RPM", color='r')
plt.xlabel("Time (s)")
plt.ylabel("RPM")
plt.legend()

plt.subplot(4, 3, 2)
plt.plot(timestamps, speed_values, label="Speed (km/h)", color='b')
plt.xlabel("Time (s)")
plt.ylabel("Speed (km/h)")
plt.legend()

plt.subplot(4, 3, 3)
plt.plot(timestamps, load_values, label="Engine Load (%)", color='g')
plt.xlabel("Time (s)")
plt.ylabel("Load (%)")
plt.legend()

plt.subplot(4, 3, 4)
plt.plot(timestamps, voltage_values, label="Battery Voltage (V)", color='m')
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.legend()

plt.subplot(4, 3, 5)
plt.plot(timestamps, coolant_temp_values, label="Coolant Temp (°C)", color='c')
plt.xlabel("Time (s)")
plt.ylabel("Coolant Temp (°C)")
plt.legend()

plt.subplot(4, 3, 6)
plt.plot(timestamps, throttle_pos_values, label="Throttle Position (%)", color='y')
plt.xlabel("Time (s")
plt.ylabel("Throttle (%)")
plt.legend()

plt.subplot(4, 3, 7)
plt.plot(timestamps, fuel_level_values, label="Fuel Level (%)", color='purple')
plt.xlabel("Time (s)")
plt.ylabel("Fuel Level (%)")
plt.legend()

plt.subplot(4, 3, 8)
plt.plot(timestamps, intake_temp_values, label="Intake Air Temp (°C)", color='brown')
plt.xlabel("Time (s)")
plt.ylabel("Intake Temp (°C)")
plt.legend()

plt.subplot(4, 3, 9)
plt.plot(timestamps, maf_values, label="MAF (g/s)", color='pink')
plt.xlabel("Time (s)")
plt.ylabel("MAF (g/s)")
plt.legend()

plt.subplot(4, 3, 10)
plt.plot(timestamps, fuel_rate_values, label="Fuel Rate (L/h)", color='gray')
plt.xlabel("Time (s)")
plt.ylabel("Fuel Rate (L/h)")
plt.legend()

plt.tight_layout()
plt.show()

connection.close()

