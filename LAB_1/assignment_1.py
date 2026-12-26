# Assignment 1: x[n] = {1, 1, 0, 0}, finite and periodic
import numpy as np
import matplotlib.pyplot as plt


def finite(n):
    return np.where((n == 0) | (n == 1), 1.0, 0.0)


def periodic(n):  # period N0 = 4
    return np.where(n % 4 < 2, 1.0, 0.0)


for name, signal, analytic in [
    ("Finite", finite, "E = 2, P = 0 (energy signal)"),
    ("Periodic", periodic, "E = inf, P = 0.5 (power signal)"),
]:
    print("\n" + name)
    for N in [100, 200, 400, 800]:
        n = np.arange(-N, N + 1)
        EN = np.sum(np.abs(signal(n)) ** 2)
        print("N = %4d  E_N = %.4f  P_N = %.6f" % (N, EN, EN / (2 * N + 1)))
    print("Analytical:", analytic)

    Nv = np.arange(1, 101)
    EN = np.array([np.sum(np.abs(signal(np.arange(-k, k + 1))) ** 2) for k in Nv])
    n = np.arange(-12, 13)

    plt.figure(figsize=(8, 7))
    plt.subplot(3, 1, 1)
    plt.stem(n, signal(n))
    plt.xlabel("n")
    plt.ylabel("x[n]")
    plt.title(name + " x[n]")
    plt.grid(True)

    plt.subplot(3, 1, 2)
    plt.plot(Nv, EN)
    plt.xlabel("N")
    plt.ylabel("E_N")
    plt.title("Energy vs N")
    plt.grid(True)

    plt.subplot(3, 1, 3)
    plt.plot(Nv, EN / (2 * Nv + 1))
    plt.xlabel("N")
    plt.ylabel("P_N")
    plt.title("Average power vs N")
    plt.grid(True)

    plt.tight_layout()

plt.show()
