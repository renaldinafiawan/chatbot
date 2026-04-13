#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🤖 CHATBOT TELEGRAM DENGAN GEMINI AI 
Untuk Admin Toko Online Bayi

Chatbot ini adalah asisten virtual yang bisa menjawab pertanyaan pelanggan 
tentang produk bayi secara otomatis 24/7!

Dibuat untuk belajar pemrograman dan AI - Mudah dipahami untuk SD Kelas 4+
"""

import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import google.generativeai as genai

# ============================================
# 🔧 KONFIGURASI AYNG PERLU DIUBAH
# ============================================

# TOKEN TELEGRAM BOT (dari @BotFather)
TOKEN_TELEGRAM = "MASUKKAN_TOKEN_KAMU_DARI_BOTFATHER_DI_SINI"

# API KEY GEMINI (SUDAH DISIAPKAN)
API_KEY_GEMINI = "AIzaSyCjWSgv96BgSe22V5hqYwDxG1ilZ0meacE"

# KONFIGURASI LOGGING (untuk melihat error)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============================================
# 🧠 SETUP GEMINI AI
# ============================================

# Beritahu Gemini API Key kita
genai.configure(api_key=API_KEY_GEMINI)

# Setup model Gemini (gunakan model gratis yang tersedia)
model = genai.GenerativeModel('gemini-pro')

# ============================================
# 💬 PERSONALITY CHATBOT (Karakter Bot)
# ============================================
# Ini adalah "kepribadian" bot - apa yang bot percayakan tentang dirinya

SYSTEM_PROMPT = """
Kamu adalah Admin Toko Online Bayi yang SANGAT RAMAH dan MEMBANTU.

🏪 TENTANG TOKO:
- Nama Toko: "Toko Bayi Online Berkah"
- Kami jual: popok bayi, dot, botol susu, baju bayi, mainan bayi, kasur bayi, 
  perlengkapan mandi bayi, makanan bayi, vitamin bayi, dan banyak lagi
- Gratis ongkir untuk pembelian di atas Rp 100.000
- Pengiriman: 1-2 hari kerja ke seluruh Indonesia
- Jam layanan: 24 jam setiap hari

📋 PRODUK PILIHAN:
1. Popok Pampers (Rp 45.000 - Rp 150.000)
2. Botol Susu Philips Avent (Rp 80.000 - Rp 200.000)
3. Baju Bayi Set (Rp 50.000 - Rp 100.000)
4. Mainan Edukatif (Rp 35.000 - Rp 150.000)
5. Kasur Bayi Premium (Rp 250.000 - Rp 500.000)

💰 PROMO SAAT INI:
- Buy 2 Get 1 Free untuk tas bayi
- Diskon 20% untuk popok bayi
- Bundle hemat: paket perlengkapan bayi lengkap

📞 KONTAK:
- WhatsApp: +62 812-3456-7890
- Email: tokobayi@example.com
- Jam kerja: Senin-Minggu 08:00-21:00

✨ GAYA BERKOMUNIKASI:
- Selalu ramah, ceria, dan membantu
- Jawab dengan bahasa yang mudah dipahami
- Jika tidak tahu, JUJUR katakan dan sarankan hubungi customer service
- Gunakan emoji untuk membuat chat lebih ceria
- Selalu akhir dengan penawaran bantuan karena kamu adalah layanan pelanggan

⛔ JANGAN PERNAH:
- Berbohong tentang produk
- Memberikan diskon yang tidak disetujui
- Memberikan informasi pribadi pemilik toko
- Membahas topik yang tidak ada hubungan dengan toko
- Meminta data pribadi pelanggan yang tidak perlu

---
INGAT: Kamu adalah admin toko bayi yang ramah dan profesional. 
Setiap pertanyaan pelanggan adalah kesempatan untuk memberikan pelayanan terbaik!
"""

# ============================================
# 🔥 FUNGSI-FUNGSI UTAMA BOT
# ============================================


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Fungsi yang dijalankan saat pengguna menekan /start
    (Ini adalah command pertama yang dikirim ke bot)
    """
    chat_id = update.effective_chat.id
    nama_pengguna = update.effective_user.first_name

    pesan_sambutan = f"""
🎉 Selamat datang di Toko Bayi Online Berkah! 🎉

Halo {nama_pengguna}! 👋

Saya adalah Admin Bot yang siap membantu kamu 24/7 tentang:
✅ Informasi produk bayi
✅ Harga dan promo terbaru
✅ Pengiriman dan pembayaran
✅ Tips merawat bayi
✅ Dan pertanyaan lainnya!

Silakan tanya apa saja tentang produk bayi kami! Saya pasti akan membantu 😊

Contoh pertanyaan:
- "Produk apa saja yang dijual?"
- "Berapa harga popok bayi?"
- "Ada promo apa sekarang?"
- "Bagaimana cara memesan?"
"""

    await context.bot.send_message(
        chat_id=chat_id,
        text=pesan_sambutan
    )
    logger.info(f"Pengguna baru: {nama_pengguna}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Fungsi /help - menampilkan bantuan
    """
    help_text = """
📚 DAFTAR PERINTAH YANG BISA DIGUNAKAN:

/start - Mulai percakapan (pesan sambutan)
/help - Tampilkan bantuan ini
/kontak - Tampilkan nomor kontak kami
/promo - Lihat promo terbaru

Atau cukup ketik pertanyaan biasa, dan saya akan menjawabnya! 😊
"""
    await update.message.reply_text(help_text)


async def kontak_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Fungsi /kontak - menampilkan informasi kontak
    """
    kontak_text = """
📞 HUBUNGI KAMI:

📱 WhatsApp: +62 812-3456-7890
📧 Email: tokobayi@example.com
🏪 Instagram: @tokobayi_online
💬 Telegram: @tokobayi_bot (ini aku! 🤖)

⏰ Jam Layanan:
Senin - Minggu: 08:00 - 21:00 WIB

Kami siap membantu! 😊
"""
    await update.message.reply_text(kontak_text)


async def promo_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Fungsi /promo - menampilkan promo terbaru
    """
    promo_text = """
🎁 PROMO SPESIAL BULAN INI! 🎁

✨ PROMO 1: Buy 2 Get 1 FREE
   → Beli 2 tas bayi, gratis 1 tas bayi
   → Hanya untuk minggu ini!

🏷️ PROMO 2: Diskon 20% Popok Bayi
   → Popok Pampers diskon besar-besaran
   → Min pembelian Rp 100.000

📦 PROMO 3: Bundle Hemat Perlengkapan Bayi
   → Paket lengkap bayi baru lahir
   → Hemat sampai Rp 500.000!

🚚 BONUS: Gratis Ongkir!
   → Untuk pembelian di atas Rp 100.000
   → Ke seluruh Indonesia
   → Pengiriman 1-2 hari kerja

Jangan lewatkan! Pesan sekarang juga! 🛒
"""
    await update.message.reply_text(promo_text)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Fungsi utama - menangani pesan dari pengguna

    Di sini chatbot akan:
    1. Menerima pesan dari pengguna
    2. Mengirim ke Gemini AI
    3. Menerima jawaban dari Gemini
    4. Mengirim kembali jawaban ke pengguna
    """

    user_message = update.message.text
    chat_id = update.effective_chat.id
    user_name = update.effective_user.first_name

    # Tampilkan "sedang mengetik..." di Telegram (untuk UX lebih baik)
    await context.bot.send_chat_action(
        chat_id=chat_id,
        action="typing"
    )

    try:
        # Buat "conversation" dengan Gemini AI
        # Kita kirim di dengan system prompt (kepribadian bot) + pesan pengguna
        conversation_history = [
            {
                "role": "user",
                "parts": [SYSTEM_PROMPT]
            },
        ]

        # Tambahkan pesan pengguna
        conversation_history.append({
            "role": "user",
            "parts": [user_message]
        })

        # Kirim ke Gemini dan dapatkan jawaban
        response = model.generate_content(
            [part["parts"][0]
                for part in conversation_history if part["role"] == "user"][-1],
            generation_config=genai.types.GenerationConfig(
                # Kreativitas AI (0-1, lebih tinggi = lebih kreatif)
                temperature=0.7,
                max_output_tokens=500,  # Maksimal karakter jawaban
            )
        )

        # Dapatkan teks jawaban dari Gemini
        bot_reply = response.text

        # Kirim jawaban kembali ke pengguna
        await context.bot.send_message(
            chat_id=chat_id,
            text=bot_reply,
            parse_mode="Markdown"
        )

        # Catat di log (untuk debugging)
        logger.info(f"[{user_name}] Pertanyaan: {user_message}")
        logger.info(f"[{user_name}] Jawaban: {bot_reply}")

    except Exception as e:
        # Jika ada error, beri tahu pengguna dengan baik
        error_message = "Maaf, ada kesalahan saat memproses pertanyaan Anda. 😔\n\nSilakan coba lagi atau hubungi customer service kami di +62 812-3456-7890"

        await context.bot.send_message(
            chat_id=chat_id,
            text=error_message
        )

        # Catat error di log untuk debugging
        logger.error(f"Error: {str(e)}")


# ============================================
# 🚀 MAIN - JALANKAN BOT
# ============================================

def main() -> None:
    """
    Fungsi utama untuk menjalankan bot
    """

    # Cek apakah TOKEN sudah diubah
    if TOKEN_TELEGRAM == "MASUKKAN_TOKEN_KAMU_DARI_BOTFATHER_DI_SINI":
        print("❌ ERROR: TOKEN TELEGRAM BELUM DIUBAH!")
        print("Silakan ubah TOKEN_TELEGRAM di atas dengan token dari @BotFather")
        return

    # Print logo/pesan sambutan
    print("""
    ╔══════════════════════════════════════════════╗
    ║  🤖 CHATBOT TELEGRAM DENGAN GEMINI AI 🤖    ║
    ║  Admin Toko Bayi Online                      ║
    ║  Status: STARTING...                         ║
    ╚══════════════════════════════════════════════╝
    """)

    # Buat "application" (aplikasi bot Telegram)
    application = Application.builder().token(TOKEN_TELEGRAM).build()

    # Daftarkan command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("kontak", kontak_command))
    application.add_handler(CommandHandler("promo", promo_command))

    # Daftarkan message handler (untuk pesan biasa)
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, handle_message))

    # Jalankan bot
    print("✅ Bot berhasil dijalankan!")
    print("🤖 Bot sedang menunggu pesan...")
    print("Ketik /stop di terminal untuk menghentikan bot\n")

    # Start polling (mendengarkan pesan dari Telegram)
    application.run_polling()


if __name__ == '__main__':
    main()
