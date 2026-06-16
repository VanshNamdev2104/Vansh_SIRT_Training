import matplotlib.pyplot as plt

data={
    "names":["Neymar","Messi","mbappe","Haaland"],
    "Goals": [5,7,6,5]

}

plt.bar(data["names"],data["Goals"])
plt.xlabel("Player name")
plt.ylabel("Goals scored")
plt.title("Goals scored by each player")
plt.show()


