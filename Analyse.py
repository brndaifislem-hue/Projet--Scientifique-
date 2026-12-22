import pandas as pd
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/brndaifislem-hue/Projet--Scientifique-/main/donnees.csv"
data = pd.read_csv(url)

print(data)
print("Moyenne :", data["temperature"].mean())
print("Maximum :", data["temperature"].max())
print("Minimum :", data["temperature"].min())

plt.bar(data["nom"], data["temperature"])
plt.title("Températures")
plt.xlabel("Nom")
plt.ylabel("Température (°C)")
plt.show()
