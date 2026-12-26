# Classifying a signal from finite computations (doubling-window test)
import numpy as np


def x1(n):  # cos(n*pi/4)
    return np.cos(n * np.pi / 4)


def x2(n):  # cos(n)
    return np.cos(n)


def x3(n):  # (0.5)^n u[n]
    x = np.zeros(len(n))
    x[n >= 0] = 0.5 ** n[n >= 0]
    return x


def x4(n):  # (1.2)^n u[n]
    x = np.zeros(len(n))
    x[n >= 0] = 1.2 ** n[n >= 0]
    return x


names = ["cos(n*pi/4)", "cos(n)", "(0.5)^n u[n]", "(1.2)^n u[n]"]
signals = [x1, x2, x3, x4]

for i in range(4):
    print("\nx[n] =", names[i])
    for N in [100, 200, 400, 800]:
        n = np.arange(-N, N + 1)
        EN = np.sum(np.abs(signals[i](n)) ** 2)
        print("N = %4d  E_N = %10.4e  P_N = %10.4e" % (N, EN, EN / (2 * N + 1)))

# E_N doubles, P_N stays constant   -> power signal
# E_N stays constant, P_N halves    -> energy signal
# E_N and P_N both keep growing     -> neither
