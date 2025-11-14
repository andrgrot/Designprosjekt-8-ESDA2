import pandas as pd
import matplotlib.pyplot as plt

filename = "Spektrum s(f).csv"
df = pd.read_csv(filename, comment='#')

freq = df["Frequency (Hz)"].to_numpy()
mag_dbv = df["Trace 2 (dBV)"].to_numpy()
mask = (freq >= 1000) & (freq <= 20000)
freq = freq[mask]
mag_dbv = mag_dbv[mask]

plt.figure(figsize=(10, 6))
plt.plot(freq, mag_dbv, color="red", linewidth=0.8, label="s(f)")
plt.title("Spektrum av det digitale signalet s(f)", fontsize=14)
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Magnitude (dB)")

plt.ylim(-80, -20)         
plt.xlim(1000, 20000)      
plt.grid(True, linestyle="--", linewidth=0.5)
plt.legend(loc="lower right")
plt.tight_layout()
plt.show()
