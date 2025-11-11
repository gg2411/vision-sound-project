import serial
import time
import re
import matplotlib.pyplot as plt

PORT = "/dev/cu.usbmodem1101"  # <- change this
BAUD = 9600

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

pattern = re.compile(r"Distance:\s*([0-9.]+)\s*cm")

distances = []
indices = []

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], '-o')
ax.set_xlabel("Sample #")
ax.set_ylabel("Distance (cm)")

i = 0
try:
    while True:
        line_raw = ser.readline().decode(errors="ignore").strip()
        if not line_raw:
            continue

        m = pattern.search(line_raw)
        if m:
            d = float(m.group(1))
            distances.append(d)
            indices.append(i)
            i += 1

            print(f"{i:3d}: {d:.2f} cm")

            line.set_xdata(indices)
            line.set_ydata(distances)
            ax.relim()
            ax.autoscale_view()
            plt.draw()
            plt.pause(0.01)

except KeyboardInterrupt:
    print("\nStopped.")
finally:
    ser.close()
