#%%
import pandas as pd
import matplotlib.pyplot as plt

d = pd.read_csv("Grocery_Transactions.csv")
d['DAY'] = pd.to_datetime(d['DATE'].str[:10])
d['HOUR'] = d['TIME'].str[:2].astype(int)

#%% How Big is This?
print(len(d), 'rows')
print(d['HOUSEHOLD_NUM'].nunique(), 'households')
# Number of households that appear only once. AKA we have 25,636 households(family/couple/single) that purchased. 

# %% How Often does One Household come back?
pph = d.groupby('HOUSEHOLD_NUM').size()
print(pph.describe())
print ('appear exactly once:', (pph == 1).sum())
# About 50% of them come once

#%% How Big is one purchase?
print(d['NET_SALES'].describe())
print('median:', d['NET_SALES'].median())
# Since the mean is higher than the median, one household/part of store/store must spend/make more $$. The median is wat i would use to describe a typical purchase. 
# The smallest value is -100 which means that 1 household stole stuff, we found/didn't find the house, and if we did find the house, we couldn't find the stuff stolen and we haven't gotten the reperations yet.
# NEVERMIND a refund for $100 is a purchase for -$100 appearently.

#%% The 5 stores
d.groupby('STORE').agg(
    total=('NET_SALES', 'sum'),
    purchases=('NET_SALES', 'size'),
    households=('HOUSEHOLD_NUM', 'nunique')
)
# Store 4 has the highest total sales with $154,579.99 and 18,538 purchases
# It also has the most households buying from it with 9,430 households.
# Store 5 has the fewest households buying from it with 1978 households. BUT look below starting ...... NOW
# Store 5 is doing the worst. It is last place in total sales, purchases, and households buying from it. BUT it does seem to specilize in Wine, with 60.1% of it's sales being wine. So maybe it's just a strange outlier or smt.
# %% The 4 Departments
d.groupby('DESCRIPTION').agg(
    total=('NET_SALES', 'sum'),
    purchases=('NET_SALES', 'size'),
    average=('NET_SALES', 'mean')
).round(2)
# Deli earns the most with $191,643.43 with 24,251 purchases
# Juice has the biggest average sale with it being $12.69
# They aren't the same department so maybe more people buy from Deli but they don't buy a lot and people spend a lot in Juice but there's not a lot of people buying from Juice.

# %% The Timeline
daily = d.groupby('DAY')['NET_SALES'].sum()
print(daily)

plt.figure(figsize=(9, 4))
plt.bar(daily.index.strftime('%d'), daily)
plt.xlabel('Day of April 2015')
plt.ylabel('Sales that day($)')
plt.show()
# The 1st day is 02/4/2015. The last day is 19/4/2015. Thus, there are 18 days that the store had purchases.
# So I was working on this in class and the teacher said that there's only $10.32 before midnight on the 19th, so it onlt shows that $10 

last = d[d['DAY'] == '2015-04-19']
print(last)
# It says that the HOUR of purchase was 0,0,& 0. The TIME says 4:00, 6:00, & 2:00. All of 19 purchases were also at store 4.

# %%
print(d['SEG_ID'].describe())

# %% WEEK 13 - Cleaning up the data
refunds = d[d['NET_SALES'] < 0]
print((len)(refunds), ' refunds totalling ', refunds['NET_SALES'].sum().round(2))
# KEEP cuz it's kinda my whole project

# %% Rows with 0 sales
print(len(d[d['NET_SALES'] == 0]), 'rows with zero sales.')
# Maybe exist cuz of coupons or voided items. Keep but note it cuz it may mean that they were unhappy with their purchase.

# %%
print(d['SEG_ID'].isna().sum(), 'rows with no segment ID.')
# Keep cuz maybe a seg id behaves by refunding alot. Only note if this is the case. If it doesn't, it doesn't really matter cuz my project ain't about seg. IDs.

# %%
print(d['DAY'].min(), 'to', d['DAY'].max())
print(d['DAY'].nunique(), 'different days.')
# Keep, but note this. Why keep? Cuz it does impact the days and thus the sales and refunds.

# %%
refunds = d[d['NET_SALES'] < 0]
refund_counts = refunds.groupby(['STORE', 'DESCRIPTION']).size()
print(refund_counts)
# Ok so Store 5 does more sales in Wine and Juice while it's bakery and deli's net sales respectively is 70 and 387. It's bakery has 1 refund and it's bakery has no refunds. 
# Note that. Definetly. Prob in the 1st graph, with the refunds for each store.

# %%
print(refunds['HOUSEHOLD_NUM'], 'households')

# %%


# %%
