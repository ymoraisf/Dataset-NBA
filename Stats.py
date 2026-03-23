import pandas as pd 

# carregar o dataset
df = pd.read_csv('NBAstuffer.csv')


print ("Top 10 Players in Points Per Game (PpG):")
# top 10 jogadores em pontos por jogo
top_points = df.sort_values("PpG", ascending=False).head(10)
print(top_points[["NAME", "TEAM", "PpG"]])


print ("Top 10 Players in Assists Per Game (ApG):")
# top 10 jogadores em assistências por jogo
top_assists = df.sort_values("ApG", ascending=False).head(10)
print(top_assists[["NAME", "TEAM", "ApG"]])


print ("Top 10 Players in Rebounds Per Game (RpG):")
# top 10 jogadores em rebotes por jogo
top_rebounds = df.sort_values("RpG", ascending=False).head(10)
print(top_rebounds[["NAME", "TEAM", "RpG"]])


print ("Top 10 Players in Steals Per Game (SpG):")
# top 10 jogadores em steals por jogo
top_steals = df.sort_values("SpG", ascending=False).head(10)
print(top_steals[["NAME", "TEAM", "SpG"]])

print ("Top 10 Players in Blocks Per Game (BpG):")
# top 10 jogadores em blocks por jogo
top_blocks = df.sort_values("BpG", ascending=False).head(10)
print(top_blocks[["NAME", "TEAM", "BpG"]])

# Calcular médias gerais desses jogadores
print ("Média dos Top 10 Jogadores em PpG, ApG, RpG, SpG e BpG:")
media_top10 = top_points[["PpG", "ApG", "RpG", "SpG", "BpG"]].mean()
print(top_points[["NAME", "TEAM", "PpG", "ApG", "RpG", "SpG", "BpG"]])

