import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(1, 1)
ax.grid()
ln1, = plt.plot([])

data = pd.read_csv('Data.csv')

def animate(i):
  data = pd.read_csv('Data.csv')
  if len(data) > 0:
    x = np.arange(len(data))
    y = data['Energy'].to_numpy()
    ln1.set_data(x, y)
    plt.xlim((0, np.max(x)))
    plt.ylim((np.min(y), np.max(y)))

ani = FuncAnimation(fig, animate, interval = 1000)
plt.show()