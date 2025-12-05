import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import os
import math



def mean(arr):
    return sum(arr) / len(arr)
def cross_correlation(x, y):
    xmean = mean(x)
    ymean = mean(y)
    denom = (sum((a - xmean) ** 2 for a in x) * sum((b - ymean) ** 2 for b in y))**.5
    if denom == 0:
        return 'N/A'
    else:
        cross_correlation = sum((x1 - xmean) * (y1 - ymean) for x1, y1 in zip(x, y)) / denom
        return cross_correlation


currdir = "complete"
fig2,ax2 = plt.subplots(4,4, figsize = (100,12))

ax2 = ax2.flatten()  

for i, filename in enumerate(os.listdir(currdir)):
    if i >= 16:
        break
    df = pd.read_csv(os.path.join(currdir, filename))
    title = filename.split('_')[0]
    ax = ax2[i]  # Just use 1D index
    ax.plot(df['Times'], df['Lick_Signal'], label="Lick frames", color="#f5474d", linewidth=.25)
    ax.plot(df['Times'], df['Stim_Signal'], label="Stimulation frames", color="#74abfc", linewidth=.25)
    ax.set_yticks([])
    ax.set_title(title)
    ax.set_xlim([0, df['Times'].iloc[-1]])
    cc = cross_correlation(df['Lick_Signal'], df['Stim_Signal'])
    cc = str(cc)[:8]
    ax.text(0.5, -0.7, f'Cross-correlation = {cc}', ha='center', va='center', transform=ax.transAxes, fontsize=10)
    ax.set_xlabel('Time')
    ax.set_ylabel('Signal')

plt.subplots_adjust(wspace=0.5, hspace=1.3)
handles, labels = ax2[0].get_legend_handles_labels()
fig2.legend(handles, labels, loc='lower right', bbox_to_anchor=(0.9, 0.1), fontsize=14)
plt.show()
