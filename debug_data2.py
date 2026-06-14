import pandas as pd

# Baca CSV tanpa cleaning
df = pd.read_csv('Klasifikasi Tingkat Kemiskinan di Indonesia.csv', sep=';')

print(f"Total baris: {len(df)}")
print(f"Baris dengan NaN di semua kolom (kecuali kolom pertama): {df.iloc[:, 1:].isna().all(axis=1).sum()}")

# Cari baris yang bermasalah
print("\n=== Baris ke-100 sampai 110 ===")
print(df.iloc[100:110])

print("\n=== Cek baris NaN ===")
null_rows = df[df.iloc[:, 1:].isna().all(axis=1)]
print(f"Jumlah baris kosong: {len(null_rows)}")
print(null_rows.head(10))

# Hapus baris kosong
df_clean = df.dropna(how='all', subset=df.columns[1:])
print(f"\n=== SETELAH CLEANING ===")
print(f"Total baris: {len(df_clean)}")

# Konversi kolom numerik
for col in df_clean.columns:
    if col not in ["Provinsi", "Kab/Kota"]:
        df_clean[col] = pd.to_numeric(
            df_clean[col].astype(str).str.strip().str.replace(',', '.'),
            errors='coerce'
        )

print(f"NaN setelah konversi: {df_clean.isna().sum().sum()}")
print("\n=== 5 Baris Pertama ===")
print(df_clean.head())
