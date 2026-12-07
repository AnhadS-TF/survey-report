#%%
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("TF_clean_class_survey_v2.csv")
#%%
df.groupby("favorite_subject")["pet"].size()

df["readers"] = df['readers'].apply(lambda x: 'Under 25 Minutes' if x < 25 else '25+ Minutes')
df.groupby("favorite_subject")["readers"].size()