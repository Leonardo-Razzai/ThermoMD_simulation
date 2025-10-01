import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(3, 1, figsize=(9, 10))

def animate(i):
  data = pd.read_csv('distribution.csv')
  if len(data) > 0:
    
    ax[0].clear()
    ax[1].clear()
    ax[2].clear()
    
    vx = np.array(data['vx'])
    vy = np.array(data['vy'])
    v = np.sqrt(vx**2 + vy**2)
    Nbins = int(np.sqrt(len(vx)))

    histx = np.histogram(vx, bins=Nbins)
    histy = np.histogram(vy, bins=Nbins)
    histv = np.histogram(v, bins=Nbins)
    
    plot_data = [histx, histy, histv]
  
    dx = histx[1][1]-histx[1][0]
    dy = histy[1][1]-histy[1][0]
    dv = histv[1][1]-histv[1][0]

    ax[0].bar(histx[1][1:], histx[0], width=dx, color = 'blue', edgecolor='blue', alpha = 0.6, label='vx')
    ax[1].bar(histy[1][1:], histy[0], width=dy,color = 'green', edgecolor='green', alpha = 0.6, label='vy')
    ax[2].bar(histv[1][1:], histv[0], width=dv, color = 'red', edgecolor='red', alpha = 0.6, label='v')
    
    names=['vx', 'vy', 'v']
    for j in range(3):
      ax[j].grid()
      ax[j].legend()
      ax[j].set_ylabel('Counts')
      ax[j].set_xlabel(names[j])
      min_x = np.min(plot_data[j][1])
      max_x = np.max(plot_data[j][1])
      min_y = np.min(plot_data[j][0])
      max_y = np.max(plot_data[j][0])
      ax[j].set_xlim(min_x - 1, max_x + 1)
      ax[j].set_ylim(min_y - 2, max_y + 0.05*max_y)
    

ani = FuncAnimation(fig, animate, interval = 1000)
plt.show()