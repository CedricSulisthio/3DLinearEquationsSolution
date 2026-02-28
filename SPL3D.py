import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from mpl_toolkits.mplot3d import Axes3D

def _add_plane_legend(ax, labels, colors):
    handles = [Patch(alpha=0.3, facecolor=c, edgecolor=c) for c in colors]  # proxy handles
    ax.legend(handles, labels, loc="upper left", frameon=True)

def plot_planes_unique(path):
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D : Tepat 1 solusi (3 bidang berpotongan di sebuah titik)")

    c1, c2, c3 = "tab:blue", "tab:orange", "tab:green"

    # Plane x = 1
    y = np.linspace(0, 4, 25)
    z = np.linspace(0, 5, 25)
    Y, Z = np.meshgrid(y, z)
    X = np.ones_like(Y) * 1.0
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c1)

    # Plane y = 2
    x = np.linspace(0, 3, 25)
    z = np.linspace(0, 5, 25)
    X, Z = np.meshgrid(x, z)
    Y = np.ones_like(X) * 2.0
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c2)

    # Plane z = 3
    x = np.linspace(0, 3, 25)
    y = np.linspace(0, 4, 25)
    X, Y = np.meshgrid(x, y)
    Z = np.ones_like(X) * 3.0
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c3)

    # Intersection point
    ax.scatter([1], [2], [3], s=60)
    ax.text(1, 2, 3, "  (1, 2, 3)")

    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_xlim(0, 3); ax.set_ylim(0, 4); ax.set_zlim(0, 5)

    _add_plane_legend(ax, [
        r"$\ell_{1}$ : x = 1",
        r"$\ell_{2}$ : y = 2",
        r"$\ell_{3}$ : z = 3",
    ], [c1, c2, c3])

    plt.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)

def plot_planes_none(path):
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D : Tidak ada solusi (2 bidang sejajar berbeda)")

    c1, c2, c3 = "tab:blue", "tab:orange", "tab:green"

    # Plane x = 0
    y = np.linspace(-2, 2, 25)
    z = np.linspace(-2, 2, 25)
    Y, Z = np.meshgrid(y, z)
    X0 = np.zeros_like(Y)
    ax.plot_surface(X0, Y, Z, alpha=0.3, color=c1)

    # Plane x = 1
    X1 = np.ones_like(Y) * 1.0
    ax.plot_surface(X1, Y, Z, alpha=0.3, color=c2)

    # Plane y = 0
    x = np.linspace(-1, 2, 25)
    z = np.linspace(-2, 2, 25)
    X, Z = np.meshgrid(x, z)
    Y0 = np.zeros_like(X)
    ax.plot_surface(X, Y0, Z, alpha=0.3, color=c3)

    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_xlim(-1, 2); ax.set_ylim(-2, 2); ax.set_zlim(-2, 2)

    _add_plane_legend(ax, [
        r"$\ell_{1}$ : x = 0",
        r"$\ell_{2}$ : x = 1",
        r"$\ell_{3}$ : y = 0",
    ], [c1, c2, c3])

    plt.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)

def plot_planes_infinite_line(path):
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D : Solusi tidak hingga (irisan berupa garis)")

    c1, c2, c3 = "tab:blue", "tab:orange", "tab:green"

    # Plane x = 0
    y = np.linspace(-2, 2, 25)
    z = np.linspace(-2, 2, 25)
    Y, Z = np.meshgrid(y, z)
    X = np.zeros_like(Y)
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c1)

    # Plane y = 0
    x = np.linspace(-2, 2, 25)
    z = np.linspace(-2, 2, 25)
    X, Z = np.meshgrid(x, z)
    Y = np.zeros_like(X)
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c2)

    # Plane x + y = 0  -> y = -x
    x = np.linspace(-2, 2, 25)
    z = np.linspace(-2, 2, 25)
    X, Z = np.meshgrid(x, z)
    Y = -X
    ax.plot_surface(X, Y, Z, alpha=0.3, color=c3)

    # Intersection line (z-axis)
    zline = np.linspace(-2, 2, 60)
    ax.plot([0]*len(zline), [0]*len(zline), zline, linewidth=3)
    ax.text(0, 0, 2.0, "  Garis solusi")  # plain text

    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_zlim(-2, 2)

    _add_plane_legend(ax, [
        r"$\ell_{1}$ : x = 0",
        r"$\ell_{2}$ : y = 0",
        r"$\ell_{3}$ : x + y = 0",
    ], [c1, c2, c3])

    plt.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)

def plot_planes_infinite_plane(path):
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D : Solusi tidak hingga (3 bidang berimpit menjadi sebuah bidang)")

    c1, c2, c3 = "tab:blue", "tab:blue", "tab:blue"

    x = np.linspace(-2, 2, 40)
    y = np.linspace(-2, 2, 40)
    X, Y = np.meshgrid(x, y)
    Z = np.zeros_like(X)
    ax.plot_surface(X, Y, Z, alpha=0.35, color=c1)

    ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_zlim(-2, 2)

    _add_plane_legend(ax, [
        r"$\ell_{1}$ : z = 0",
        r"$\ell_{2}$ : 2z = 0",
        r"$\ell_{3}$ : -z = 0",
    ], [c1, c2, c3])

    plt.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)

if __name__ == "__main__":
    plot_planes_unique("spl_3d_unique.png")
    plot_planes_none("spl_3d_none.png")
    plot_planes_infinite_line("spl_3d_infinite_line.png")
    plot_planes_infinite_plane("spl_3d_infinite_plane.png")
    print("Selesai : 4 gambar 3D tersimpan di folder yang sama dengan program ini.")