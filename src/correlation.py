import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlation(df):
    corr = df.corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, cmap="coolwarm")
    plt.title("Feature Correlation Heatmap")
    plt.show()

