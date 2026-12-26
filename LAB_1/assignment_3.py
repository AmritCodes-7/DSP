# Assignment 3: x[n] = delta[n]
import numpy as np
import matplotlib.pyplot as plt


def signal(n):
    return np.where(n == 0, 1.0, 0.0)


# Doubling-window test
for N in [100, 200, 400, 800]:
    n = np.arange(-N, N + 1)
    EN = np.sum(np.abs(signal(n)) ** 2)
    PN = EN / (2 * N + 1)
    print("N = %4d  E_N = %.4f  P_N = %.6f" % (N, EN, PN))
print("Analytical: E = 1, P = 0 (energy signal)")

# E_N and P_N for N = 1 to 100
Nv = np.arange(1, 101)
EN = np.array([np.sum(np.abs(signal(np.arange(-k, k + 1))) ** 2) for k in Nv])
PN = EN / (2 * Nv + 1)

n = np.arange(-20, 21)
x = signal(n)

plt.figure(figsize=(8, 7))
plt.subplot(3, 1, 1)
plt.stem(n, x)
plt.xlabel("n")
plt.ylabel("x[n]")
plt.title("x[n]")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(Nv, EN)
plt.xlabel("N")
plt.ylabel("E_N")
plt.title("Energy vs N")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(Nv, PN)
plt.xlabel("N")
plt.ylabel("P_N")
plt.title("Average power vs N")
plt.grid(True)

plt.tight_layout()
plt.show()
