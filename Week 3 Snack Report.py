#%%
import pandas as pd
import matplotlib.pyplot as plt

#%%
snacks = pd.read_csv("snack_votes.csv")
ranked = snacks.sort_values("votes", ascending=False)

#%% #creates a cell
plt.figure(figsize=(9,5))
plt.bar(ranked["snack"], ranked["votes"], color ="#00FF00")
plt.title("Favorite snacks in our class")
plt.xlabel("Snack")
plt.ylabel("Number of votes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("snack_chart.png", dpi=150)

plt.show()
# %%
winner=ranked.iloc[0]
print(f"{winner['snack']} won with {winner['votes']} votes")
print(f"Total votes cast: {snacks['votes'].sum()}")
# %%
#Terminal Commands!
#cd = move you to a subfolder, cd .. moves to the parent folder
#run python files using python3 "File Name.py" 