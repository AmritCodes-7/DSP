# Energy and power of x[n] = cos(n)

import numpy as np
import matplotlib.pyplot as plt

Nmax = 100
N = np.arange(1, Nmax + 1)
EN = np.zeros(Nmax)
PN = np.zeros(Nmax)

for k in range(1, Nmax + 1):
    n = np.arange(-k, k + 1)
    x = np.cos(n)
    EN[k - 1] = np.sum(np.abs(x) ** 2)
    PN[k - 1] = EN[k - 1] / (2 * k + 1)

print("N = %d: E_N = %.4f, P_N = %.4f" % (Nmax, EN[-1], PN[-1]))

n = np.arange(-20, 21)
x = np.cos(n)

plt.figure()

plt.subplot(3, 1, 1)
plt.stem(n, x)
plt.xlabel("n")
plt.ylabel("x[n]")
plt.title("x[n] = cos(n)")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(N, EN)
plt.xlabel("N")
plt.ylabel("E_N")
plt.title("Energy vs N")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(N, PN)
plt.xlabel("N")
plt.ylabel("P_N")
plt.title("Average power vs N")
plt.grid(True)

plt.tight_layout()
plt.show()
