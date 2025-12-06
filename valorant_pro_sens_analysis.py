import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("pro_sens_data.csv")

df["eDPI"] = df["dpi"] * df["sens"]

print("Preview of the data:")
print(df.head(), "\n")

avg_edpi = df["eDPI"].mean()
min_edpi = df["eDPI"].min()
max_edpi = df["eDPI"].max()

print("Average eDPI:", round(avg_edpi, 2))
print("Minimum eDPI:", round(min_edpi, 2))
print("Maximum eDPI:", round(max_edpi, 2), "\n")

plt.hist(df["eDPI"], bins=8)
plt.title("Distribution of eDPI Among Valorant Pros")
plt.xlabel("eDPI")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

plt.scatter(df["sens"], df["eDPI"])
plt.title("Sensitivity vs eDPI")
plt.xlabel("Sensitivity")
plt.ylabel("eDPI")
plt.tight_layout()
plt.show()

print("Most players seem to fall around eDPI ~", int(avg_edpi))
