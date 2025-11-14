import pandas as pd
import matplotlib.pyplot as plt

filename = "Scope y(t).csv"  
df = pd.read_csv(filename, comment='#')

time = df["Time (s)"].to_numpy()
voltage_V = df["Channel 2 (V)"].to_numpy()
voltage_mv = voltage_V * 1000 

plt.figure(figsize=(11, 5))
plt.plot(time, voltage_mv, color="red", linewidth=1.2, label="y(t)")
plt.title("y(t)", fontsize=16, fontweight="bold")
plt.xlabel("Tid (s)")
plt.ylabel("Spenning (mV)")
plt.grid(True, linestyle="--", linewidth=0.6)
plt.legend(loc="upper right")
plt.tight_layout()
plt.show()
