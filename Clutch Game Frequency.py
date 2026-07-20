#Clutch Game Frequency

import matplotlib.pyplot as plt
import numpy as np

# Data
labels = ['Regular Season', 'Playoffs']
proportions = [0.40, 0.43]
errors = [0.047, 0.094]

x = np.arange(len(labels))

# Plot
plt.figure()
bars = plt.bar(x, proportions, yerr=errors, capsize=8, color = ['blue','red'])

# Add text labels above bars
for i in range(len(x)):
    plt.text(x[i], proportions[i] + 0.02,
             f"{proportions[i]:.2f} ± {errors[i]:.3f}",
             ha='center')
# Labels and title
plt.xticks(x, labels)
plt.ylabel('Clutch Game Frequency')
plt.title('Clutch Game Frequency with 95% Confidence Intervals')

plt.ylim(0, 0.65)

plt.show()

"""Results can vary up to 10.5% in either direction meaning that there is much room for error
which is why the test is not very significant"""