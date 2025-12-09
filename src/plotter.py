import matplotlib.pyplot as plt
from .stats import get_column_values

def plot_column(data, column):
    values = get_column_values(data, column)
    plt.plot(values)
    plt.title(f"{column} values")
    plt.xlabel("Index")
    plt.ylabel(column)
    plt.savefig(f"{column}_chart.png")
    plt.close()
