import numpy as np
import matplotlib.pyplot as plt


def plot_functions():
    # Generate data
    x = np.linspace(0.1, 10, 400)  # avoid log(0)
    y_cos = np.cos(x)
    y_tanh = np.tanh(x)
    y_log = np.log(x)

    # Create graph
    plt.figure(figsize=(10, 6))

    plt.plot(x, y_cos, label="cos(x)")
    plt.plot(x, y_tanh, label="tanh(x)")
    plt.plot(x, y_log, label="log(x)")

    plt.title("Mathematical Functions")
    plt.xlabel("x")
    plt.ylabel("Function Value")

    plt.legend()
    plt.grid(True)

    plt.show()


if __name__ == "__main__":
    plot_functions()
