# 🤖 CHATBOT TELEGRAM DENGAN GEMINI AI

## Tutorial Lengkap untuk Siswa SD Kelas 4+

Selamat datang! Panduan ini akan membantu kamu membuat chatbot Telegram yang bisa berbicara dengan kecerdasan buatan Google (Gemini AI). **Semua tools yang digunakan GRATIS!**

---

## 📋 DAFTAR ISI

1. [Persiapan](#persiapan)
2. [Instalasi Langkah Demi Langkah](#instalasi-langkah-demi-langkah)
3. [Membuat Bot di Telegram](#membuat-bot-di-telegram)
4. [Menjalankan Chatbot](#menjalankan-chatbot)
5. [Testing Bot](#testing-bot)
6. [Troubleshooting](#troubleshooting)
7. [Tips Modifikasi](#tips-modifikasi)

---

## 🛠️ PERSIAPAN

Pastikan kamu sudah punya:

- ✅ **Laptop atau Komputer** (Windows, Mac, atau Linux)
- ✅ **Internet** yang stabil
- ✅ **Aplikasi Telegram** (download di App Store atau Play Store)
- ✅ **Akun Google** (untuk Gemini AI)

---

## 🚀 INSTALASI LANGKAH DEMI LANGKAH

### STEP 1: Install Python

**Kenapa?** Python adalah bahasa pemrograman yang kita gunakan untuk membuat bot.

**Caranya:**

1. Buka website: **https://www.python.org**
2. Klik tombol **"Downloads"** (besar di tengah halaman)
3. Pilih versi terbaru (Python 3.11 atau lebih)
4. Download file installer untuk Windows/Mac/Linux
5. **PENTING:** Saat instalasi, CENTANG opsi **"Add Python to PATH"**
6. Klik "Install Now"
7. Tunggu sampai selesai (biasanya 2-3 menit)

**Cek Apakah Sudah Terinstall:**

```bash
python --version
```

Jika keluar angka versi (misal: `Python 3.11.0`), berarti sudah berhasil! ✅

---

### STEP 2: Install Visual Studio Code (Text Editor)

**Kenapa?** VS Code adalah tempat kita menulis kode program.

**Caranya:**

1. Buka: **https://code.visualstudio.com**
2. Klik tombol besar "Download"
3. Pilih sesuai sistem operasi (Windows, Mac, atau Linux)
4. Install seperti program biasa
5. Buka VS Code setelah selesai

---

### STEP 3: Download Folder Project Ini

Semua file yang kamu butuhkan sudah ada di folder ini:

```
ChatbotBayi/
├── chatbot.py           ← File utama (otak chatbot)
├── requirements.txt     ← Daftar library yang perlu
├── README.md           ← File ini
└── tutorial_chatbot.html ← Panduan visual
```

---

### STEP 4: Buat Bot di Telegram (Dapatkan TOKEN)

**Ini adalah langkah paling penting! TOKEN adalah "password" untuk mengontrol bot kamu.**

#### Caranya:

1. **Buka Telegram** (aplikasi atau web)

2. **Cari bot bernama `@BotFather`** (robot resmi Telegram untuk membuat bot)
   - Tekan tombol **(+)** untuk mulai chat baru
   - Cari "@BotFather"
   - Klik dan buka

3. **Kirim pesan `/start`** dan tunggu respons

4. **Kirim pesan `/newbot`** untuk membuat bot baru

5. **Bot Father akan bertanya nama bot kamu:**
   - Jawab dengan nama yang unik (misal: `TokoLayananKusuMyBot`)
   - Nama harus berakhir dengan "bot"

6. **Bot Father akan memberikan TOKEN:**

   ```
   Use this token to access the HTTP API:
   123456789:ABCdefGHIjklmnoPQRstuvWXYZ_1234567890
   ```

7. **SIMPAN TOKEN TERSEBUT!** Ini yang kita butuhkan.

---

## 📝 SETUP CHATBOT

### STEP 1: Buka File chatbot.py

1. Buka folder project di VS Code
2. Klik file **`chatbot.py`**
3. Cari baris yang berisi:

   ```python
   TOKEN_TELEGRAM = "MASUKKAN_TOKEN_KAMU_DARI_BOTFATHER_DI_SINI"
   ```

4. Ganti dengan TOKEN kamu (yang dari BotFather):

   ```python
   TOKEN_TELEGRAM = "123456789:ABCdefGHIjklmnoPQRstuvWXYZ_1234567890"
   ```

5. **JANGAN LUPA SIMPAN** (Ctrl + S)

### STEP 2: Install Library Python

Library adalah "kotak alat" yang sudah siap pakai.

**Caranya:**

1. Buka **Command Prompt** (Windows):
   - Tekan tombol **Windows + R**
   - Ketik: `cmd`
   - Tekan Enter

2. Arahkan ke folder project:

   ```bash
   cd Desktop
   cd ChatbotBayi
   ```

   (Atau sesuaikan dengan lokasi folder kamu)

3. Jalankan perintah:

   ```bash
   pip install -r requirements.txt
   ```

4. **TUNGGU** sampai instalasi selesai (mungkin butuh 2-3 menit)

5. Jika muncul tulisan "Successfully installed", berarti BERHASIL! ✅

**Jika Ada Error?**

- Pastikan Python sudah terinstall dengan benar
- Coba: `python --version`
- Coba update pip: `pip install --upgrade pip`

---

## 🚀 MENJALANKAN CHATBOT

### Caranya:

1. **Buka Command Prompt** (seperti sebelumnya)
2. **Masuk ke folder project:**

   ```bash
   cd Desktop/ChatbotBayi
   ```

3. **Jalankan bot:**

   ```bash
   python chatbot.py
   ```

4. **Tunggu sampai muncul pesan:** "Bot berhasil dijalankan! 🤖 Bot sedang menunggu pesan..."

5. **Jangan tutup Command Prompt!** Bot harus tetap berjalan agar menerima pesan.

---

## 📱 TESTING BOT DI TELEGRAM

### Caranya:

1. **Buka Telegram**

2. **Cari bot kamu** dengan nama yang kamu buat di BotFather
   - Contoh: `@TokoLayananKusuMyBot`

3. **Klik dan buka bot**

4. **Klik tombol "START"** atau ketik `/start`

5. **Bot akan memberikan pesan sambutan:**

   ```
   🎉 Selamat datang di Toko Bayi Online Berkah! 🎉
   Halo! 👋
   ...
   ```

6. **Coba tanyakan sesuatu:**
   - "Halo, siapa nama kamu?"
   - "Produk apa saja yang dijual?"
   - "Berapa harga popok ?"
   - "Ada promo apa?"

7. **Bot akan menjawab dengan AI:** 🎉

---

## 🐛 TROUBLESHOOTING (Jika Ada Masalah)

### ❌ Bot Tidak Merespons

**Kemungkinan penyebab:**

- Command Prompt tertutup (bot harus tetap jalan)
- Internet tidak stabil
- TOKEN salah

**Solusi:**

1. Pastikan Command Prompt masih menjalankan `python chatbot.py`
2. Restart bot: tutup Command Prompt, buka lagi, jalankan `python chatbot.py`
3. Cek TOKEN di chatbot.py (harus sesuai dengan yang dari BotFather)

### ❌ Error "No module named 'telegram'"

**Penyebab:** Library belum terinstall dengan benar

**Solusi:**

```bash
pip install python-telegram-bot
pip install google-generativeai
```

### ❌ Error "Invalid token provided"

**Penyebab:** TOKEN salah atau kosong

**Solusi:**

1. Cek kembali TOKEN di file chatbot.py
2. Pastikan tidak ada spasi sebelum atau sesudah TOKEN
3. Copy TOKEN langsung dari BotFather sekali lagi

### ❌ Error "python: command not found"

**Penyebab:** Python belum terinstall atau tidak ada di PATH

**Solusi:**

1. Download dan install Python dari python.org
2. **PENTING:** Centang "Add Python to PATH" saat instalasi
3. Restart Command Prompt dan coba lagi

---

## 🎨 TIPS MODIFIKASI BOT

### Mengubah Karakter Bot (Toko yang Dijual)

Buka file **chatbot.py** dan cari bagian:

```python
SYSTEM_PROMPT = """
Kamu adalah Admin Toko Online Bayi yang SANGAT RAMAH dan MEMBANTU.
...
"""
```

**Ganti menjadi karakter yang kamu inginkan:**

#### Contoh 1: Toko Mainan

```python
SYSTEM_PROMPT = """
Kamu adalah Admin Toko Mainan Edukatif yang ceria dan ramah.

🎮 TENTANG TOKO:
- Nama Toko: "Toko Mainan Edukatif Cilik"
- Kami jual: robot edukatif, puzzle, board game, lego, action figure, dll
- Gratis ongkir untuk pembelian di atas Rp 150.000
...
"""
```

#### Contoh 2: Toko Buku

```python
SYSTEM_PROMPT = """
Kamu adalah Admin Toko Buku Online yang ramah.

📚 TENTANG TOKO:
- Nama Toko: "Perpustakaan Digital"
- Kami jual: buku cerita anak, novel, manga, komik, e-book
...
"""
```

**Habis mengubah:**

1. Simpan file (Ctrl + S)
2. Restart bot (tutup dan jalankan lagi)
3. Bot akan punya karakter baru! 🎉

### Mengubah Pesan Sambutan

Cari fungsi `async def start()` dan ubah isi `pesan_sambutan`:

```python
pesan_sambutan = f"""
🎉 Selamat datang di Toko Mainanku! 🎉
...
"""
```

### Menambah Command Baru

Contoh menambah command `/jadwal`:

```python
async def jadwal_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    jadwal_text = """
⏰ JADWAL TOKO:
Senin - Jumat: 08:00 - 20:00
Sabtu: 08:00 - 21:00
Minggu: 10:00 - 19:00
"""
    await update.message.reply_text(jadwal_text)

# Di fungsi main(), tambahkan:
application.add_handler(CommandHandler("jadwal", jadwal_command))
```

---

## 📚 KONSEP PENTING

### 🔐 TOKEN

- Itu adalah password rahasia bot kamu
- **JANGAN PERNAH DIBAGIKAN** ke orang lain!
- Jika bobol, buat bot baru

### 🤖 BOT

- Program otomatis yang bisa berbicara
- Hidup selama command prompt dibuka
- Bisa di-customize sesuai keinginan

### 🧠 GEMINI AI

- Kecerdasan buatan dari Google
- Bisa memahami pertanyaan dan menjawab
- GRATIS untuk usage terbatas

### 🔗 API

- Jembatan komunikasi antara bot dan layanan (Telegram, Gemini)
- Seperti telepon untuk bot berkomunikasi

---

## 🎓 LANGKAH SELANJUTNYA

Setelah bot jalan dengan sukses, kamu bisa:

1. **Ubah Karakter Bot** - Jadikan admin toko pilihanmu
2. **Tambah Fitur** - Masukkan database produk nyata
3. **Share ke Teman** - Lihat reaksi mereka!
4. **Pelajari Python Lebih Lanjut** - Cari tutorial di YouTube
5. **Bikin Bot Telegram Lain** - Ada yang tidak terbatas!

---

## 🆘 BUTUH BANTUAN?

Jika masih ada yang tidak jelas:

1. **Baca ulang tutorial HTML** yang ada di folder
2. **Cek error message** di Command Prompt
3. **Coba debug** dengan copy-paste error ke Google
4. **Bertanya ke guru/orang tua** - Mereka pasti bisa membantu!

---

## 🎉 SELAMAT!

Kamu sudah belajar membuat chatbot dengan AI - kemampuan yang sama digunakan oleh programmer profesional di perusahaan besar!

**Ingat:**

- ✅ Setiap error adalah kesempatan belajar
- ✅ Terus bereksperimen dan jangan takut salah
- ✅ Programming adalah seni, bukan sains - ada banyak cara untuk solve satu masalah

**Happy Coding! 💻✨**

---

## 📄 FILE STRUKTUR

```
ChatbotBayi/
├── chatbot.py                    # File utama bot (yang dijalankan)
├── requirements.txt              # Daftar library Python
├── README.md                     # Panduan ini
├── tutorial_chatbot.html         # Tutorial visual (buka di browser)
└── config.txt (opsional)         # Penyimpanan token & API key
```

---

## 📞 INFORMASI TAMBAHAN

- **Python Official:** https://www.python.org
- **VS Code:** https://code.visualstudio.com
- **Telegram Bot API:** https://core.telegram.org/bots
- **Google Gemini:** https://ai.google.dev

---

**Dibuat dengan ❤️ untuk belajar**  
_Versi 1.0 - 2024_
