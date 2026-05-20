# pip install pyshorteners
import pyshorteners

link = input("🔗 Uzun linkni kiriting: ")
print("⏳ Qisqartirilmoqda...")
try:
    s = pyshorteners.Shortener()
    print(f"🚀 Qisqa link: {s.tinyurl.short(link)}")
except Exception as e:
    print("❌ Xatolik yuz berdi.")