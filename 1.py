import numpy as np
import matplotlib.pyplot as plt
V = 0.1
dt = 0.001
N = 20000
angles = [5, 15, 30, 45]

def simulate(sign):
    trajectories = []
    for a in angles:
        alpha = np.deg2rad(a)
        x, y = 1.0, 0.0
        vx = V * np.cos(alpha)
        vy = V * np.sin(alpha)

        X, Y = [], []

        for _ in range(N):
            r = np.sqrt(x + y)
            if r < 0.01:
                break

            ax = -sign * x / (r**3)
            ay = -sign * y / (r**3)

            vx += ax * dt
            vy += ay * dt
            x += vx * dt
            y += vy * dt

            X.append(x)
            Y.append(y)

        trajectories.append((X, Y))
    return trajectories

plt.figure()
traj_same = simulate(sign=1)

for (X, Y), a in zip(traj_same, angles):
    plt.plot(X, Y, label=f"α = {a}°")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Одинаковые знаки зарядов")
plt.legend()
plt.grid()
plt.show()

plt.figure()
traj_diff = simulate(sign=-1)

for (X, Y), a in zip(traj_diff, angles):
    plt.plot(X, Y, label=f"α = {a}°")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Разные знаки зарядов")
plt.legend()
plt.grid()
plt.show()
