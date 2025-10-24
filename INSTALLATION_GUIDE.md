# 📱 Panduan Instalasi Lengkap
## Sistem Pakar Identifikasi Kerusakan Smartphone

---

## 📋 Daftar Isi

1. [Prerequisites](#prerequisites)
2. [Struktur File Lengkap](#struktur-file-lengkap)
3. [Instalasi Step-by-Step](#instalasi-step-by-step)
4. [Membuat File __init__.py](#membuat-file-__init__py)
5. [Verifikasi Instalasi](#verifikasi-instalasi)
6. [Troubleshooting](#troubleshooting)
7. [FAQ](#faq)

---

## Prerequisites

### System Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, atau Linux
- **Python**: Version 3.8 atau lebih tinggi
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: Minimum 500MB free space
- **Internet**: Untuk download dependencies

### Software Requirements
```bash
# Check Python version
python --version  # atau python3 --version

# Check pip version
pip --version  # atau pip3 --version

# Install Git (jika belum ada)
git --version
```

---

## Struktur File Lengkap

Pastikan struktur file Anda seperti berikut:

```
smartphone-expert-system/
│
├── README.md
├── requirements.txt
├── main.py
├── INSTALLATION_GUIDE.md
│
├── config/
│   ├── __init__.py          ← BUAT FILE INI
│   └── settings.py
│
├── knowledge_base/
│   ├── __init__.py          ← BUAT FILE INI
│   ├── rules.json
│   ├── symptoms.json
│   ├── diagnoses.json
│   └── kb_manager.py
│
├── inference_engine/
│   ├── __init__.py          ← BUAT FILE INI
│   ├── forward_chaining.py
│   ├── backward_chaining.py
│   └── certainty_factor.py
│
├── ui/
│   ├── __init__.py          ← BUAT FILE INI
│   ├── streamlit_app.py
│   └── styles.py
│
├── utils/
│   ├── __init__.py          ← BUAT FILE INI
│   ├── logger.py
│   ├── export.py
│   └── validator.py
│
├── tests/
│   ├── __init__.py          ← BUAT FILE INI
│   └── test_cases.py
│
├── logs/                    ← AKAN DIBUAT OTOMATIS
├── exports/                 ← AKAN DIBUAT OTOMATIS
└── .gitignore              ← OPSIONAL
```

---

## Instalasi Step-by-Step

### Step 1: Clone atau Download Project

**Opsi A: Via Git**
```bash
git clone https://github.com/username/smartphone-expert-system.git
cd smartphone-expert-system
```

**Opsi B: Manual Download**
1. Download semua file dari sumber
2. Extract ke folder `smartphone-expert-system`
3. Buka terminal/command prompt di folder tersebut

### Step 2: Buat Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Anda akan melihat `(venv)` di awal command prompt Anda.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Jika ada error**, coba:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Step 4: Verifikasi Instalasi Dependencies

```bash
python -c "import streamlit; print('Streamlit:', streamlit.__version__)"
python -c "import pandas; print('Pandas:', pandas.__version__)"
python -c "from fpdf import FPDF; print('FPDF: OK')"
```

---

## Membuat File __init__.py

File `__init__.py` diperlukan agar Python mengenali folder sebagai package.

### 1. config/__init__.py

Buat file `config/__init__.py` dengan isi:

```python
"""
Configuration Module
Konfigurasi sistem pakar smartphone
"""

from .settings import *

__version__ = '1.0.0'
__all__ = [
    'KNOWLEDGE_BASE_DIR',
    'RULES_FILE',
    'SYMPTOMS_FILE',
    'DIAGNOSES_FILE',
    'INFERENCE_SETTINGS',
    'CF_SETTINGS'
]
```

### 2. knowledge_base/__init__.py

Buat file `knowledge_base/__init__.py` dengan isi:

```python
"""
Knowledge Base Module
Manajemen knowledge base sistem pakar
"""

from .kb_manager import KnowledgeBaseManager

__version__ = '1.0.0'
__all__ = ['KnowledgeBaseManager']
```

### 3. inference_engine/__init__.py

Buat file `inference_engine/__init__.py` dengan isi:

```python
"""
Inference Engine Module
Forward chaining, backward chaining, dan certainty factor
"""

from .forward_chaining import ForwardChaining
from .backward_chaining import BackwardChaining
from .certainty_factor import CertaintyFactor, CFCalculator

__version__ = '1.0.0'
__all__ = [
    'ForwardChaining',
    'BackwardChaining',
    'CertaintyFactor',
    'CFCalculator'
]
```

### 4. ui/__init__.py

Buat file `ui/__init__.py` dengan isi:

```python
"""
User Interface Module
Streamlit UI components
"""

__version__ = '1.0.0'
__all__ = []
```

### 5. utils/__init__.py

Buat file `utils/__init__.py` dengan isi:

```python
"""
Utilities Module
Logger, exporter, dan validator
"""

from .logger import SmartphoneExpertLogger, get_logger
from .export import DiagnosisExporter
from .validator import InputValidator, DataSanitizer

__version__ = '1.0.0'
__all__ = [
    'SmartphoneExpertLogger',
    'get_logger',
    'DiagnosisExporter',
    'InputValidator',
    'DataSanitizer'
]
```

### 6. tests/__init__.py

Buat file `tests/__init__.py` dengan isi:

```python
"""
Test Module
Test cases untuk sistem pakar
"""

__version__ = '1.0.0'
__all__ = []
```

---

## Verifikasi Instalasi

### Test 1: Import Modules

Buat file `test_import.py`:

```python
"""Test import semua modules"""

print("Testing imports...")

try:
    from config.settings import KNOWLEDGE_BASE_DIR
    print("✅ config module OK")
except Exception as e:
    print(f"❌ config module FAILED: {e}")

try:
    from knowledge_base.kb_manager import KnowledgeBaseManager
    print("✅ knowledge_base module OK")
except Exception as e:
    print(f"❌ knowledge_base module FAILED: {e}")

try:
    from inference_engine.forward_chaining import ForwardChaining
    print("✅ inference_engine module OK")
except Exception as e:
    print(f"❌ inference_engine module FAILED: {e}")

try:
    from utils.logger import get_logger
    print("✅ utils module OK")
except Exception as e:
    print(f"❌ utils module FAILED: {e}")

print("\nAll imports successful!")
```

Jalankan:
```bash
python test_import.py
```

### Test 2: Run Test Cases

```bash
python tests/test_cases.py
```

Expected output:
- Semua test cases dijalankan
- Summary dengan pass/fail ratio
- Test report file dibuat

### Test 3: Run Streamlit App

```bash
streamlit run main.py
```

Expected output:
- Browser otomatis terbuka di `http://localhost:8501`
- Aplikasi tampil dengan UI yang benar
- Tidak ada error di console

---

## Troubleshooting

### Problem 1: ModuleNotFoundError

**Error:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
pip install streamlit
```

### Problem 2: Import Error dari Local Modules

**Error:**
```
ModuleNotFoundError: No module named 'inference_engine'
```

**Solution:**
1. Pastikan semua file `__init__.py` ada
2. Run dari root directory project
3. Tambahkan ke `PYTHONPATH`:

```bash
# Windows
set PYTHONPATH=%CD%

# macOS/Linux
export PYTHONPATH=$(pwd)
```

### Problem 3: JSON Files Not Found

**Error:**
```
FileNotFoundError: knowledge_base/rules.json
```

**Solution:**
1. Pastikan file JSON ada di folder `knowledge_base/`
2. Check path di `config/settings.py`
3. Run dari root directory

### Problem 4: Permission Denied saat Create Directories

**Error:**
```
PermissionError: [Errno 13] Permission denied: 'logs'
```

**Solution:**
```bash
# Windows (run as Administrator)
# atau
chmod -R 755 .

# macOS/Linux
sudo chmod -R 755 .
```

### Problem 5: FPDF Import Error

**Error:**
```
ImportError: cannot import name 'FPDF' from 'fpdf'
```

**Solution:**
```bash
pip uninstall fpdf fpdf2
pip install fpdf==1.7.2
```

---

## FAQ

### Q1: Apakah bisa run tanpa virtual environment?

**A:** Bisa, tapi **sangat tidak disarankan**. Virtual environment mencegah konflik dengan package lain di sistem Anda.

### Q2: Berapa lama proses instalasi?

**A:** Sekitar 5-10 menit tergantung kecepatan internet untuk download dependencies.

### Q3: Apakah perlu internet untuk run aplikasi?

**A:** Tidak. Setelah instalasi, aplikasi bisa run offline.

### Q4: Bagaimana cara update knowledge base?

**A:** Edit file JSON di folder `knowledge_base/` atau gunakan UI Knowledge Management.

### Q5: Apakah bisa dijalankan di Raspberry Pi?

**A:** Ya, selama Python 3.8+ terinstall dan RAM cukup (minimum 2GB).

### Q6: Bagaimana cara export ke executable (.exe)?

**A:** Gunakan PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --add-data "knowledge_base:knowledge_base" main.py
```

### Q7: Error "Streamlit is unable to run"

**A:** Pastikan tidak ada aplikasi lain yang menggunakan port 8501, atau ganti port:

```bash
streamlit run main.py --server.port 8502
```

---

## Additional Resources

### Documentation Links
- [Streamlit Docs](https://docs.streamlit.io/)
- [Python Official Docs](https://docs.python.org/3/)
- [FPDF Tutorial](http://www.fpdf.org/)

### Video Tutorials
- How to Install Python: [Link]
- Virtual Environment Setup: [Link]
- Streamlit Quickstart: [Link]

### Contact & Support
- Email: kelompok2.inf313@university.ac.id
- GitHub Issues: [Repository Issues]
- Discord: [Server Link]

---

## Quick Start Commands

Setelah instalasi selesai, berikut command yang sering digunakan:

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run application
streamlit run main.py

# Run tests
python tests/test_cases.py

# Deactivate virtual environment
deactivate
```

---

## Checklist Instalasi

Gunakan checklist ini untuk memastikan instalasi lengkap:

- [ ] Python 3.8+ terinstall
- [ ] Virtual environment dibuat
- [ ] Dependencies terinstall (`requirements.txt`)
- [ ] Semua file `__init__.py` dibuat
- [ ] Folder `knowledge_base/` berisi 3 file JSON
- [ ] Test import berhasil
- [ ] Test cases berhasil dijalankan
- [ ] Streamlit app bisa dibuka
- [ ] Tidak ada error saat diagnosis

---

## .gitignore (Opsional)

Jika menggunakan Git, buat file `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# System
.DS_Store
Thumbs.db

# Logs
logs/
*.log

# Exports
exports/*.pdf
exports/*.json
exports/*.csv

# Test outputs
test_report_*.txt
session_*.json

# Temporary files
*.tmp
*.bak
~*
```

---

## Next Steps

Setelah instalasi berhasil:

1. **Baca README.md** untuk memahami cara penggunaan
2. **Jalankan test cases** untuk memverifikasi sistem
3. **Eksplor UI** dengan membuka Streamlit app
4. **Coba diagnosis** dengan beberapa gejala
5. **Pelajari knowledge base** di folder `knowledge_base/`
6. **Modifikasi rules** sesuai kebutuhan
7. **Export hasil** diagnosis ke PDF

---

## Production Deployment (Advanced)

### Deploy ke Streamlit Cloud

1. Push code ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy

### Deploy ke Heroku

```bash
# Install Heroku CLI
heroku login

# Create app
heroku create smartphone-expert-system

# Add buildpack
heroku buildpacks:set heroku/python

# Create Procfile
echo "web: streamlit run main.py --server.port=$PORT" > Procfile

# Deploy
git push heroku main
```

### Deploy ke Docker

Buat `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build dan run:

```bash
docker build -t smartphone-expert-system .
docker run -p 8501:8501 smartphone-expert-system
```

---

## Performance Optimization Tips

### 1. Cache Knowledge Base

Di `main.py`, gunakan `@st.cache_data`:

```python
@st.cache_data
def load_knowledge_base():
    # Load KB files
    pass
```

### 2. Optimize JSON Loading

Gunakan `ujson` untuk faster JSON parsing:

```bash
pip install ujson
```

```python
import ujson as json
```

### 3. Enable Compression

Di config Streamlit (`.streamlit/config.toml`):

```toml
[server]
enableCompression = true
```

---

## Security Best Practices

1. **Jangan commit sensitive data** ke Git
2. **Gunakan environment variables** untuk credentials
3. **Validate user input** di semua form
4. **Sanitize data** sebelum save ke file
5. **Regular backup** knowledge base

---

## Maintenance Guide

### Weekly Tasks
- [ ] Backup knowledge base files
- [ ] Check logs untuk errors
- [ ] Clear old exports/logs

### Monthly Tasks
- [ ] Update dependencies
- [ ] Review and update rules
- [ ] Analyze usage statistics
- [ ] Performance optimization

### Quarterly Tasks
- [ ] Major version update
- [ ] Knowledge base expansion
- [ ] User feedback integration
- [ ] Security audit

---

## Development Workflow

Untuk developer yang ingin berkontribusi:

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/username/smartphone-expert-system.git
cd smartphone-expert-system

# Create branch
git checkout -b feature/new-feature

# Make changes
# ...

# Run tests
python tests/test_cases.py

# Commit changes
git add .
git commit -m "Add new feature"

# Push to GitHub
git push origin feature/new-feature

# Create Pull Request
```

### Code Style

Gunakan:
- **PEP 8** untuk Python code style
- **Type hints** untuk function parameters
- **Docstrings** untuk dokumentasi
- **Comments** untuk complex logic

### Testing

Sebelum commit, pastikan:
- [ ] All tests pass
- [ ] No linting errors
- [ ] Documentation updated
- [ ] No breaking changes

---

## Upgrade Guide

### From Version 1.0 to 1.1

```bash
# Backup current version
cp -r smartphone-expert-system smartphone-expert-system-v1.0

# Pull new version
git pull origin main

# Update dependencies
pip install -r requirements.txt --upgrade

# Migrate knowledge base (if needed)
python scripts/migrate_kb.py

# Run tests
python tests/test_cases.py
```

---

## Uninstallation

Jika ingin uninstall sistem:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv/  # Linux/macOS
rmdir /s venv  # Windows

# Remove project folder
cd ..
rm -rf smartphone-expert-system/  # Linux/macOS
rmdir /s smartphone-expert-system  # Windows
```

---

## License

MIT License - lihat file LICENSE untuk detail.

---

## Contributors

**Kelompok 2 - INF313 Kecerdasan Artifisial**

- NADIA MAGHDALENA
- MUHAMMAD SIDQI ALFAREZA
- IRFAN SYAHPUTRA
- DEA ZASQIA PASARIBU MALAU
- HALIM ELSA PUTRA
- KHAIRUL BARRI FAIZ

---

## Acknowledgments

Terima kasih kepada:
- Dosen Pembimbing: [Nama Dosen]
- Referensi Jurnal: Zhang et al., Kumar & Sharma, Chen et al.
- Streamlit Team untuk framework yang amazing
- Python Community

---

## Version History

### v1.0.0 (2025-09-20)
- ✨ Initial release
- ✅ 55 rules, 60 symptoms, 30 diagnoses
- ✅ Forward & backward chaining
- ✅ Certainty factor implementation
- ✅ Streamlit UI
- ✅ PDF export
- ✅ Comprehensive testing

### Future Releases
- v1.1.0: Multi-language support
- v1.2.0: Image-based diagnosis
- v2.0.0: Machine learning integration

---

**📱 Selamat menggunakan Sistem Pakar Smartphone!**

Jika ada pertanyaan, jangan ragu untuk membuka issue di GitHub atau menghubungi tim developer.

**Happy Diagnosing! 🔧**