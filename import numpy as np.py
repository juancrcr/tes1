import numpy as np
import matplotlib.pyplot as plt

q1 = np.radians(40)
q2 = np.radians(30)
L1 = 28
L2 = 26

def transform(theta, L):
    return np.array([
        [np.cos(theta), -np.sin(theta), L * np.cos(theta)],
        [np.sin(theta),  np.cos(theta), L * np.sin(theta)],
        [0,              0,             1]
    ])

T1 = transform(q1, L1)
T2 = transform(q2, L2)

T_total = T1 @ T2
x_end = T_total[0, 2]
y_end = T_total[1, 2]

print(f"Koordinat akhir ujung kaki: ({x_end:.2f}, {y_end:.2f})")

plt.figure()
plt.plot([0, L1*np.cos(q1)], [0, L1*np.sin(q1)], 'ro-')
plt.plot([L1*np.cos(q1), x_end], [L1*np.sin(q1), y_end], 'go-')
plt.title("Forward Kinematics 2DoF dengan Homogeneous Matrix")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.axis('equal')
plt.show()