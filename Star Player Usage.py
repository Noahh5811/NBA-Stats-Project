import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'player': ['Giannis','Steph','Jokic','Tatum','Shai'],
    'usage_rs': [32, 29.3, 26.3, 29.6, 33.6],
    'usage_po': [31.4, 30.4, 30.1, 28, 32.2],
    'off_rating_rs': [122, 115, 134, 121, 129],
    'off_rating_po': [119, 119, 129, 115, 120]
})

df['change_usage'] = df['usage_po'] - df['usage_rs']
df['change_off_rating'] = df['off_rating_po'] - df['off_rating_rs']

x = df['change_usage']
y = df['change_off_rating']

# Compute slope and intercept (least squares formula)
slope = np.cov(x, y, bias=True)[0][1] / np.var(x)
intercept = y.mean() - slope * x.mean()

print(f"Regression equation: ΔOffRating = {intercept:.2f} + {slope:.2f} * ΔUsage")
""" For every +1% increase in usage from regular season to playoffs,
offensive rating increases by about 0.71 points per 100 possessions (on average)"""
""" If a player’s usage doesn’t change, their offensive rating is expected
to drop by about 4 points in the playoffs."""


plt.scatter(x, y, color='blue')
plt.plot(x, intercept + slope * x, color='red', linewidth=2)
plt.xlabel('ΔUsage (PO - RS)')
plt.ylabel('ΔOffensive Rating (PO - RS)')
plt.title('Change in Offensive Rating vs Change in Usage')
for i, player in enumerate(df['player']):
    plt.text(x[i]+0.05, y[i]+0.05, player)
plt.show()

""" Players above the line → performed better than expected based on their usage change.
    Players below the line → performed worse than expected based on their usage change.
    Points left of zero (ΔUsage < 0) → players who saw their role decrease in playoffs.
    Points right of zero (ΔUsage > 0) → players who got more usage in playoffs."""
    
    