#Recreate and expand on the survey analysis notebook file frpm week 2 BUT in python
#%%
import pandas as pd
import matplotlib.pyplot as plt
survey = pd.read_csv("class_survey.csv")

subject_counts = (survey["favorite_subject"].value_counts())
subject_counts#checking if the program knows what subject_counts is
# %%
plt.bar(subject_counts.index, subject_counts.values)
plt.xlabel("Subjects")
plt.ylabel("Number of Students")
plt.title("Our Favorite Subjects")
plt.show()
# %%
plt.hist(survey["minutes_gaming"], bins=8, color="blue", edgecolor="white")

plt.xlabel("Minutes Gaming")
plt.ylabel("Number of Students")
plt.title("Minutes Students spend Gaming")
plt.show()
print(f"Average: {survey['minutes_gaming'].mean():.1f} minutes")

# %%
plt.scatter(survey["minutes_reading"], survey["hours_sleep"], color="purple")
plt.xlabel("Minutes Reading")
plt.ylabel("Hours Sleeping")
plt.title("Does minutes reading affect hours of sleep?")
plt.show()

# %%
