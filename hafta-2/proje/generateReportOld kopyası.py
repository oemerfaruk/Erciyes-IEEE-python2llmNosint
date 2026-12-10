import sqlite3
import json
import urllib.request
from datetime import datetime

DB_PATH = "arxiv_papers.db"
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "gemma4:e4b"

# 1. ADIM: Veritabanından makaleleri okuma
def get_papers(db_path: str) -> list[dict]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # Satırları sözlük (dict) gibi okumak için
    rows = conn.execute("SELECT title, abstract, authors, link FROM papers").fetchall()
    conn.close()
    return [dict(row) for row in rows]


# 2. ADIM: OSINT odağına göre en ilgili ilk 10 makaleyi seçme
def select_top_10(papers: list[dict]) -> list[dict]:
    keywords = [
        "osint", "intelligence", "security", "vulnerability", "attack",
        "surveillance", "sigint", "radar", "satellite", "privacy", "deception"
    ]
    
    scored = []
    for p in papers:
        text = (p["title"] + " " + p["abstract"]).lower()
        # Başlık ve özette geçen anahtar kelime sayısına göre puanla
        score = sum(text.count(kw) for kw in keywords)
        scored.append((score, p))
        
    # En yüksek puanlı 10 makaleyi döndür
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:10]]


# 3. ADIM: Ollama ile akademik & OSINT analizi yapma
def analyze_with_ollama(papers: list[dict]) -> str:
    system_prompt = (
        "Sen OSINT (Açık Kaynak İstihbaratı) ve siber güvenlik alanında uzman bir akademik analistsin. "
        "Sana verilen 10 makaleyi incele ve Türkçe olarak şu 3 başlıkta net bir Markdown raporu yaz:\n"
        "1. Genel Özet (Günün öne çıkan eğilimleri)\n"
        "2. Makaleler Arası Bağlantılar (Hangi çalışmalar birbirini tamamlıyor veya ortak bir tehdide odaklanıyor?)\n"
        "3. Seçilen 10 Makalenin Kısa Değerlendirmesi (Her biri için 2-3 cümlelik teknik öz ve OSINT çıkarımı)"
    )

    # 10 makaleyi modelin okuyacağı tek bir metin haline getiriyoruz
    articles_text = ""
    for i, p in enumerate(papers, 1):
        articles_text += f"\n[{i}] {p['title']}\nYazarlar: {p['authors']}\nLink: {p['link']}\nÖzet: {p['abstract']}\n"

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"İşte seçilen 10 makale:\n{articles_text}"}
        ],
        "stream": False
    }

    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        data = json.loads(response.read().decode("utf-8"))
        return data["message"]["content"]


# 4. ADIM: Raporu Markdown dosyasına kaydetme
def main():
    papers = get_papers(DB_PATH)
    print(f"Veritabanından {len(papers)} makale okundu.")

    top_10 = select_top_10(papers)
    print("En ilgili 10 makale seçildi. Ollama analiz ediyor...")

    report = analyze_with_ollama(top_10)

    filename = f"osint_rapor_{datetime.now().strftime('%Y-%m-%d')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Günlük OSINT & Akademik Literatür Raporu\n\n{report}")

    print(f"Tamamlandı! Rapor kaydedildi: {filename}")


if __name__ == "__main__":
    main()
