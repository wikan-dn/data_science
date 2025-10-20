import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def explore_data(df):
    print("\n 5 Baris Utama")
    df.head()
    df.info()
    df.describe()
    df.isnull().sum()

def corellation_heatmap(df):
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    plt.title("Korelasi Heatmap")
    plt.show()
