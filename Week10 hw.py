# ALL of the Week9 hw. I'm low key just copy pasting then i'ma make the changes
#%%
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("TF_clean_class_survey_v2.csv")
# %%
d = df.dropna(subset=['hours_sleep', 'minutes_gaming']) #Only keeps students who answered both
fig, axes = plt.subplots(1, 2, figsize=(10, 4)) #axes[0] = left chart and axes[1] = right chart

#Left panel time!
axes[0].scatter(d['minutes_gaming'], d['minutes_reading'])
axes[0].set_xlabel('Minutes Gaming')
axes[0].set_ylabel('Minutes Reading')
axes[0].set_ylim(0,12)
axes[0].set_title('Every Student that answered both(37)')


# Righty now
d["gaming_group"] = d['minutes_gaming'].apply(lambda x: 'Under 90 Minutes' if x < 90 else '90+ Minutes')
g = (d.groupby('gaming_group')['hours_sleep'].agg(['mean', 'count']).round(2))
g = g.reindex(['Under 90 Minutes', '90+ Minutes'])

axes[1].bar(g.index, g['mean'])
axes[1].set_ylim(0,60)
axes[1].set_ylabel('Average minutes reading')
axes[1].set_xlabel(' Minutes Gaming')

for i, (mean, n) in enumerate(zip(g['mean'], g['count'])):
    label = f'{int(round(mean))} min'
    label = label + f'\n({n} students)'
    axes[1].text(i,mean + 5, label, ha="center", fontsize=11)

axes[1].axhline(d['hours_sleep'].mean(), color='red', linestyle='--')
fig.suptitle("Students who don't game a lot  read a lot - Around 45 minutes reading.")
plt.tight_layout()
