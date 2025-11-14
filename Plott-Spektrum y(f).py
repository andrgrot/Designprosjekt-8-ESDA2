import pandas as pd
import matplotlib.pyplot as plt

filename = "Spektrum y(f).csv"
df = pd.read_csv(filename, comment='#')

freq = df["Frequency (Hz)"].to_numpy()
mag_dbv = df["Trace 2 (dBV)"].to_numpy()

mask = (freq >= 1000) & (freq <= 20000)
freq = freq[mask]
mag_dbv = mag_dbv[mask]

plt.figure(figsize=(10, 6))
plt.plot(freq, mag_dbv, color="royalblue", linewidth=0.8, label="y(f)")
plt.title("Spektrum av filtrert signal y(f)", fontsize=14)
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Demping (dB)")

plt.ylim(-100, -40)
plt.xlim(1000, 20000)

plt.axvline(3480, linestyle="--", color="red", linewidth=1.5)
plt.legend(["y(f)", "f_0: 3480 Hz"], loc="upper right")

plt.grid(True, linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()
