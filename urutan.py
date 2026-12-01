import pandas as pd

# 1. Masing-masing Betweenness Centrality
df_bet = pd.read_csv("hasil_betweenness_centrality.csv")
df_bet = df_bet.sort_values(
    by=["betweenesscentrality", "Id"], ascending=[False, True]
).reset_index(drop=True)
df_bet.insert(0, "Peringkat", range(1, len(df_bet) + 1))
df_bet.to_csv("hasil_betweenness_centrality_urut.csv", index=False)

# 2. Masing-masing Closeness Centrality
df_clo = pd.read_csv("hasil_closeness_centrality.csv")
df_clo = df_clo.sort_values(
    by=["closnesscentrality", "Id"], ascending=[False, True]
).reset_index(drop=True)
df_clo.insert(0, "Peringkat", range(1, len(df_clo) + 1))
df_clo.to_csv("hasil_closeness_centrality_urut.csv", index=False)

# 3. Masing-masing Degree Centrality
df_deg = pd.read_csv("hasil_degree_centrality.csv")
df_deg = df_deg.sort_values(
    by=["Degree", "outdegree", "indegree", "Id"],
    ascending=[False, False, False, True],
).reset_index(drop=True)
df_deg.insert(0, "Peringkat", range(1, len(df_deg) + 1))
df_deg.to_csv("hasil_degree_centrality_urut.csv", index=False)

print("Selesai! Masing-masing file sudah diurutkan terpisah.")