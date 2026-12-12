import numpy as np
import matplotlib.pyplot as plt
import 实验程序集 as s
x=np.arange(-6,6,0.1)
y=s.relu(x)
plt.plot(x,y)
plt.ylim(-0.1,6.1)
plt.show()
