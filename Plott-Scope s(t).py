import pandas as pd
import matplotlib.pyplot as plt

filename = "Scope s(t).csv"  
df = pd.read_csv(filename, comment='#')

time_s = df["Time (s)"].to_numpy()
voltage = df["Channel 2 (V)"].to_numpy()
time_ms = time_s * 1000

plt.figure(figsize=(11, 5))
plt.plot(time_ms, voltage, color="royalblue", linewidth=1.2, label="s(t)")
plt.title("s(t)", fontsize=16, fontweight="bold")
plt.xlabel("Tid (ms)")       # <-- endret
plt.ylabel("Spenning (V)")
plt.grid(True, linestyle="--", linewidth=0.6)
plt.legend(loc="upper right")
plt.tight_layout()
plt.show()
