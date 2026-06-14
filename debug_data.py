import pandas as pd

df = pd.read_csv('Klasifikasi Tingkat Kemiskinan di Indonesia.csv', sep=';')

print("=== CEK DATA SEBELUM KONVERSI ===")
print(df[['Kab/Kota', 'Indeks Pembangunan Manusia', 'Umur Harapan Hidup (Tahun)']].head(5))

# Konversi seperti di app.py
for col in df.columns:
    if col not in ["Provinsi", "Kab/Kota"]:
        df[col] = pd.to_numeric(
            df[col].astype(str).str.strip().str.replace(',', '.'),
            errors='coerce'
        )

print("\n=== CEK DATA SETELAH KONVERSI ===")
print(df[['Kab/Kota', 'Indeks Pembangunan Manusia', 'Umur Harapan Hidup (Tahun)']].head(5))

print("\n=== CEK NaN ===")
print(f"Total NaN di setiap kolom:")
print(df.isna().sum())

# Test fungsi cari_daerah
print("\n=== TEST CARI DAERAH ===")
hasil = None
for _, row in df.iterrows():
    daerah = str(row["Kab/Kota"]).lower()
    if daerah == "simeulue":
        print(f"Ditemukan: {row['Kab/Kota']}")
        print(f"Indeks Pembangunan Manusia: {row['Indeks Pembangunan Manusia']}")
        print(f"Umur Harapan Hidup (Tahun): {row['Umur Harapan Hidup (Tahun)']}")
        hasil = row
        break

if hasil is None:
    print("Data tidak ditemukan")
