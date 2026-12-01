import re
import pandas as pd

df = pd.read_csv("dataset_ai_indonesia_375.csv")

# 1. Hapus duplikat id & baris kosong pada tweet/username
df = df.drop_duplicates(subset=["id"]).dropna(subset=["username", "tweet"]).copy()

# 2. Standarisasi username & tanggal
df["username_clean"] = df["username"].astype(str).str.strip().str.lower()
df["tanggal_utc"] = pd.to_datetime(df["tanggal"], utc=True)
df["tanggal_wib"] = df["tanggal_utc"].dt.tz_convert("Asia/Jakarta")

# 3. Ekstrak mention untuk kebutuhan relasi jaringan
df["mentions"] = df["tweet"].apply(
    lambda txt: [m.lower() for m in re.findall(r"@([A-Za-z0-9_]+)", str(txt))]
)

# 4. Buat kolom teks bersih (tanpa menimpa tweet asli)
df["tweet_clean"] = (
    df["tweet"]
    .astype(str)
    .str.replace(r"https?://\S+|www\.\S+", "", regex=True)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

df.to_csv("dataset_ai_indonesia_375_bersih.csv", index=False)