import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# ==========================================
# Membaca Dataset
# ==========================================

df = pd.read_csv("Klasifikasi Tingkat Kemiskinan di Indonesia.csv", delimiter=";")

# Hapus kolom Provinsi dan Kab/Kota (tidak numerik)
df = df.drop(["Provinsi", "Kab/Kota"], axis=1)

# Konversi semua kolom (kecuali target) ke numerik
# Gunakan pd.to_numeric dengan replace koma desimal
for col in df.columns:
    if col != "Klasifikasi Kemiskinan":
        df[col] = pd.to_numeric(
            df[col].astype(str).str.strip().str.replace(',', '.'),
            errors='coerce'
        )

# Hapus baris dengan NaN
df = df.dropna()

# Pisahkan fitur dan target
X = df.drop("Klasifikasi Kemiskinan", axis=1)
y = df["Klasifikasi Kemiskinan"]

# Encoding Label
le = LabelEncoder()
y = le.fit_transform(y)

# Normalisasi
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

# Model Random Forest
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Prediksi
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)

print("Akurasi Model:", round(acc*100,2), "%")

# Simpan Model
pickle.dump(model, open("model_kemiskinan.pkl","wb"))

# Simpan Scaler
pickle.dump(scaler, open("scaler.pkl","wb"))

# Simpan Encoder
pickle.dump(le, open("label_encoder.pkl","wb"))

print("Model berhasil disimpan")

# Prediksi
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)

print("Akurasi Model:", round(acc*100,2), "%")

# Simpan Model
pickle.dump(model, open("model_kemiskinan.pkl","wb"))

# Simpan Scaler
pickle.dump(scaler, open("scaler.pkl","wb"))

# Simpan Encoder
pickle.dump(le, open("label_encoder.pkl","wb"))

print("Model berhasil disimpan")