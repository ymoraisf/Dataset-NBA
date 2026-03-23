import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# carregar o dataset
df = pd.read_csv('NBAstuffer.csv')

# top 10 jogadores em pontos por jogo
top_points = df.sort_values("PpG", ascending=False).head(10)


# criar um gráfico de barras para os top 10 pontuadores
plt.figure(figsize=(10,6))
ax = sns.barplot(x="PpG", y="NAME", data=top_points, palette="Reds_r")

for i, v in enumerate(top_points["PpG"]):
    ax.text(v + 0.3, i, str(round(v,1)), color='black', va='center')

plt.title("Top 10 Jogadores da NBA - Pontos por Jogo", fontsize=14)
plt.xlabel("Pontos por Jogo (PPG)")
plt.ylabel("Jogadores")
plt.show()