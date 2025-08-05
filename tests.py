msg="In questo script provo le liberei esterne"
print(msg)

import numpy as np
import scipy.integrate as integrate
import matplotlib.pyplot as plt
import pandas as pd

print("provo numpy")

a=np.array([1,2,3,4,5])
print("Numpy mean:", np.mean(a))

print("provo scipy")

def eq(x):
    return x**2

result, error = integrate.quad(eq, 0, 1)
print("Scipy integration result:", result)
print("Scipy integration error estimate:", error)

print("provo matplotlib")
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.show()

print("provo pandas")
data = {'col1': [1, 2, 3], 'col2': [4, 5, 6]}
df = pd.DataFrame(data)
print(df)
print("Pandas mean of col1:", df['col1'].mean())
print("Pandas mean of col2:", df['col2'].mean())
print("Script completato con successo!")


