
import matplotlib.pyplot as plt

def plot_data(actual, predicted):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(actual, label='Actual')
    ax.plot(predicted, label='Predicted')
    ax.legend()
    ax.set_title("Actual vs Predicted")
    return fig
