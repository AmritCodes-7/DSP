# Assignment 4: x[n] = exp(j(n*pi/4 + 7*pi/4))
import numpy as np
import matplotlib.pyplot as plt

def signal(n):
    return np.exp(1j * (n * np.pi / 4 + 7 * np.pi / 4))

# Doubling-window test
for N in [100, 200, 400, 800]:
    n = np.arange(-N, N + 1)
    EN = np.sum(np.abs(signal(n)) ** 2)
    PN = EN / (2 * N + 1)
    print("N = %4d  E_N = %.4f  P_N = %.6f" % (N, EN, PN))
print("Analytical: E = inf, P = 1 (power signal)")

# E_N and P_N for N = 1 to 100
Nv = np.arange(1, 101)
EN = np.array([np.sum(np.abs(signal(np.arange(-k, k + 1))) ** 2) for k in Nv])
PN = EN / (2 * Nv + 1)

n = np.arange(-20, 21)
x = signal(n)

plt.figure(figsize=(8, 11))
plt.subplot(5, 1, 1)
plt.stem(n, np.real(x))
plt.xlabel("n")
plt.ylabel("Re{x[n]}")
plt.title("Real part")
plt.grid(True)

plt.subplot(5, 1, 2)
plt.stem(n, np.imag(x))
plt.xlabel("n")
plt.ylabel("Im{x[n]}")
plt.title("Imaginary part")
plt.grid(True)

plt.subplot(5, 1, 3)
plt.stem(n, np.abs(x))
plt.xlabel("n")
plt.ylabel("|x[n]|")
plt.title("Magnitude")
plt.grid(True)

plt.subplot(5, 1, 4)
plt.plot(Nv, EN)
plt.xlabel("N")
plt.ylabel("E_N")
plt.title("Energy vs N")
plt.grid(True)

plt.subplot(5, 1, 5)
plt.plot(Nv, PN)
plt.xlabel("N")
plt.ylabel("P_N")
plt.title("Average power vs N")
plt.grid(True)

plt.tight_layout()
plt.show()