# 🚀 Quick Start Guide
## Sistem Pakar Smartphone - Mulai dalam 5 Menit!

---

## ⚡ Super Quick Start (TL;DR)

```bash
# 1. Clone project
git clone https://github.com/username/smartphone-expert-system.git
cd smartphone-expert-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run app
streamlit run main.py
```

Buka browser di `http://localhost:8501` dan mulai diagnosis! 🎉

---

## 📦 Instalasi Lengkap (5 Menit)

### Step 1: Setup (1 menit)

```bash
# Create virtual environment
python -m venv venv

# Activate
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### Step 2: Install (2 menit)

```bash
# Install all dependencies
pip install -r requirements.txt
```

### Step 3: Create __init__.py Files (1 menit)

Buat file kosong `__init__.py` di setiap folder:

```bash
# Linux/macOS
touch config/__init__.py
touch knowledge_base/__init__.py
touch inference_engine/__init__.py
touch ui/__init__.py
touch utils/__init__.py
touch tests/__init__.py

# Windows PowerShell
New-Item config/__init__.py
New-Item knowledge_base/__init__.py
New-Item inference_engine/__init__.py
New-Item ui/__init__.py
New-Item utils/__init__.py
New-Item tests/__init__.py
```

### Step 4: Test & Run (1 menit)

```bash
# Test installation
python tests/test_cases.py

# Run app
streamlit run main.py
```

---

## 🎯 Penggunaan Dasar

### 1. Diagnosis Kerusakan

1. Buka aplikasi di browser
2. Pilih menu **"Diagnosis"** di sidebar
3. Pilih gejala yang dialami:
   - Contoh: "Touchscreen tidak merespons"
   - Contoh: "Layar tampil normal"
   - Contoh: "Tombol fisik berfungsi"
4. Atur tingkat keyakinan (slider 0-1)
5. Klik **"Diagnosa Sekarang"**
6. Lihat hasil diagnosis dengan confidence level
7. Baca penjelasan reasoning dan rekomendasi solusi

### 2. Melihat Riwayat

1. Pilih menu **"Riwayat"**
2. Lihat semua diagnosis sebelumnya
3. Klik untuk melihat detail

### 3. Export ke PDF

1. Setelah diagnosis
2. Klik tombol **"Export to PDF"**
3. PDF akan tersimpan di folder `exports/`

---

## 🧪 Test Cases

### Test Case 1: Touchscreen Tidak Merespons

**Gejala:**
- touchscreen_tidak_respons
- layar_tampil_normal
- tombol_fisik_berfungsi

**Expected Result:**
- Diagnosis: Kerusakan Touchscreen Digitizer
- Confidence: ~88%
- Tipe: Hardware

### Test Case 2: Baterai Cepat Habis

**Gejala:**
- baterai_cepat_habis
- smartphone_terasa_panas
- baterai_berumur_lebih_2tahun

**Expected Result:**
- Diagnosis: Degradasi Baterai
- Confidence: ~90%
- Tipe: Hardware

### Test Case 3: Tidak Bisa Charging

**Gejala:**
- tidak_bisa_charging
- kabel_data_berfungsi
- charger_berfungsi

**Expected Result:**
- Diagnosis: Kerusakan Port USB
- Confidence: ~85%
- Tipe: Hardware

---

## 📊 Knowledge Base Overview

### Rules
- **Total**: 55 rules
- **Format**: IF-THEN dengan Certainty Factor
- **Categories**: Display, Battery, Charging, Performance, dll
- **File**: `knowledge_base/rules.json`

### Symptoms
- **Total**: 60 symptoms
- **Categories**: 13 kategori (Display, Battery, dll)
- **File**: `knowledge_base/symptoms.json`

### Diagnoses
- **Total**: 30 diagnoses
- **Types**: Hardware, Software, Hybrid
- **File**: `knowledge_base/diagnoses.json`

---

## 🔧 Customization Quick Tips

### Menambah Rule Baru

Edit `knowledge_base/rules.json`:

```json
"R56": {
  "id": "R56",
  "category": "custom",
  "IF": ["gejala_1", "gejala_2"],
  "THEN": "diagnosis_baru",
  "CF": 0.8,
  "description": "Deskripsi rule baru"
}
```

### Menambah Symptom Baru

Edit `knowledge_base/symptoms.json`:

```json
"gejala_baru": {
  "id": "gejala_baru",
  "name": "Nama Gejala",
  "category": "general",
  "description": "Deskripsi gejala",
  "severity": "medium"
}
```

### Menambah Diagnosis Baru

Edit `knowledge_base/diagnoses.json`:

```json
"diagnosis_baru": {
  "id": "diagnosis_baru",
  "name": "Nama Diagnosis",
  "type": "hardware",
  "description": "Deskripsi diagnosis",
  "causes": ["Penyebab 1", "Penyebab 2"],
  "solutions": [
    {
      "step": 1,
      "action": "Langkah perbaikan",
      "detail": "Detail langkah"
    }
  ]
}
```

---

## 🐛 Troubleshooting Cepat

### Error: Module Not Found

```bash
# Re-install dependencies
pip install -r requirements.txt --force-reinstall
```

### Error: Port Already in Use

```bash
# Use different port
streamlit run main.py --server.port 8502
```

### Error: Permission Denied

```bash
# Linux/macOS
chmod -R 755 .

# Windows: Run as Administrator
```

### Knowledge Base Not Loading

```bash
# Check if files exist
ls knowledge_base/*.json

# Validate JSON
python -m json.tool knowledge_base/rules.json
```

---

## 📚 Useful Commands

### Development

```bash
# Run tests
python tests/test_cases.py

# Check imports
python -c "from inference_engine.forward_chaining import ForwardChaining; print('OK')"

# Clear cache
rm -rf __pycache__ */__pycache__
```

### Production

```bash
# Run with custom config
streamlit run main.py --server.port 8080 --server.address 0.0.0.0

# Run in background
nohup streamlit run main.py &

# Check running processes
ps aux | grep streamlit
```

---

## 🎓 Learning Resources

### Code Structure

```
main.py              → Entry point, Streamlit UI
├── config/          → Configuration settings
├── knowledge_base/  → Rules, symptoms, diagnoses
├── inference_engine/→ Forward/backward chaining, CF
├── utils/           → Logger, exporter, validator
└── tests/           → Test cases
```

### Key Files to Understand

1. **main.py**: UI dan user interaction
2. **forward_chaining.py**: Inference engine utama
3. **certainty_factor.py**: Perhitungan CF
4. **rules.json**: Knowledge base rules
5. **kb_manager.py**: CRUD operations untuk KB

---

## 💡 Pro Tips

### 1. Keyboard Shortcuts (Streamlit)

- `R`: Rerun app
- `C`: Clear cache
- `?`: Show keyboard shortcuts

### 2. Debug Mode

Tambahkan di `main.py`:

```python
import streamlit as st
st.set_option('deprecation.showPyplotGlobalUse', False)
st.set_option('client.showErrorDetails', True)
```

### 3. Custom Styling

Edit CSS di `ui/styles.py` untuk customization tampilan.

### 4. Logging

Check logs di folder `logs/` untuk debugging:

```bash
tail -f logs/system.log
```

### 5. Export Formats

System support multiple export formats:
- PDF: Full report dengan reasoning
- JSON: Machine-readable format
- CSV: Untuk analisis data

---

## 🔗 Quick Links

- **Full Documentation**: [README.md](README.md)
- **Installation Guide**: [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
- **Technical Report**: [LAPORAN_TEKNIS.md](LAPORAN_TEKNIS.md)
- **GitHub Issues**: [Report Bug](https://github.com/username/smartphone-expert-system/issues)

---

## 🎯 Next Steps

Setelah setup berhasil:

1. ✅ **Explore UI** - Coba semua fitur
2. ✅ **Run Tests** - Pastikan semua test pass
3. ✅ **Read Docs** - Pahami sistem lebih dalam
4. ✅ **Customize KB** - Tambah rules sesuai kebutuhan
5. ✅ **Share Feedback** - Berikan masukan untuk improvement

---

## 📧 Support

**Email**: kelompok2.inf313@university.ac.id

**GitHub**: [Create Issue](https://github.com/username/smartphone-expert-system/issues)

**Discord**: [Join Server](https://discord.gg/xxxxx)

---

## ⭐ Star the Project!

Jika project ini membantu, jangan lupa kasih ⭐ di GitHub!

```bash
# Share with friends
git clone https://github.com/username/smartphone-expert-system.git
```

---

**Developed with ❤️ by Kelompok 2 - INF313 Kecerdasan Artifisial**

**Happy Diagnosing! 🔧📱**