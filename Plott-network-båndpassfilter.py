import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

filename = "Network-båndpassfilter.csv"
df = pd.read_csv(filename, comment='#')
freq = df["Frequency (Hz)"].to_numpy()
mag = df["Channel 2 Magnitude (dB)"].to_numpy()

peak_idx = np.argmax(mag)
peak_freq = freq[peak_idx]
peak_mag = mag[peak_idx]
target_level = peak_mag - 3
left_idx = np.argmin(np.abs(mag[:peak_idx] - target_level))
left_3db_freq = freq[left_idx]
right_idx = peak_idx + np.argmin(np.abs(mag[peak_idx:] - target_level))
right_3db_freq = freq[right_idx]

plt.figure(figsize=(11, 6))

plt.semilogx(freq, mag, color="orange", linewidth=2,
             label="Demping (dB)")

ref_freq = 3480
plt.axvline(ref_freq, linestyle="--", color="teal", linewidth=1.8,
            label=f"f_0: {ref_freq} Hz")

text = (
    f"Peak: {peak_freq:.1f} Hz\n"
    f"-3 dB venstre: {left_3db_freq:.1f} Hz\n"
    f"-3 dB høyre: {right_3db_freq:.1f} Hz"
)

plt.plot([], [], ' ', label=text)
plt.legend(loc="upper right", frameon=True)
plt.title("Båndpassfilter – Frekvensrespons", fontsize=16, fontweight="bold")
plt.xlabel("Frekvens (Hz)")
plt.ylabel("Demping (dB)")
plt.grid(True, which="both", linestyle="--", linewidth=0.6)
plt.show()
