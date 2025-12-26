import numpy as np
import matplotlib.pyplot as plt
m = 4.0          
V = 1.0          
dt = 0.001
N = 20000

b_values = [0.1, 0.3, 0.5, 0.8]

plt.figure()

for b in b_values:
    x = 1.0      
    y = b       
    vx = -V      
    vy = 0.0

    X, Y = [], []

    for _ in range(N):
        r = np.sqrt(x + y)
        if r < 0.01:    
            break

        ax = x / (r**3)
        ay = y / (r**3)

        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt

        X.append(x)
        Y.append(y)

    plt.plot(X, Y, label=f"b = {b}")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Эксперимент Резерфорда: траектории α-частицы")
plt.legend()
plt.grid()
plt.show()
