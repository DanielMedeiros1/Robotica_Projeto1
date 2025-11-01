import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.animation import FuncAnimation

P = np.array([
    [26.3, 0, 7.7],
    [29.5, 4.8, 0],
    [29.5, -4.4, 0],
    [20, 0, 0]
])

faces = [
    [P[0], P[1], P[2]],
    [P[0], P[1], P[3]],
    [P[0], P[2], P[3]],
    [P[1], P[2], P[3]]
]


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Tetraedro
ax.add_collection3d(Poly3DCollection(faces, facecolors='cyan', alpha=0.5, edgecolors='k'))

# Pontos e rótulos
ax.scatter(P[:, 0], P[:, 1], P[:, 2], color='r', s=50)
for i, (x, y, z) in enumerate(P):
    ax.text(x, y, z, f'P{i+1}', color='b')


ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Tetraedro 3D com Animação')

# Ajusta escala automática dos eixos
all_points = P.flatten()
ax.set_box_aspect([1, 1, 1])
ax.auto_scale_xyz(P[:,0], P[:,1], P[:,2])

# Função de rotação
def rotate(angle):
    ax.view_init(elev=20, azim=angle)

# Animação
ani = FuncAnimation(fig, rotate, frames=np.arange(0, 360, 0.5), interval=50)

plt.show()
