import sqlite3
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

RSS_URL = "https://rss.arxiv.org/rss/cs.AI+cs.LG+cs.CR+stat.ML"
DB_PATH = "arxiv_papers.db"

NS = {
    "arxiv": "http://arxiv.org/schemas/atom",
    "dc": "http://purl.org/dc/elements/1.1/",
}


def init_db(db_path: str):
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS papers (
                guid TEXT PRIMARY KEY,
                arxiv_id TEXT,
                title TEXT NOT NULL,
                link TEXT,
                pdf_link TEXT,
                abstract TEXT,
                authors TEXT,
                categories TEXT,
                announce_type TEXT,
                pub_date TEXT,
                fetched_at TEXT
            )
        """)
        conn.commit()

def clean_abstract(raw_desc: str) -> str:
    if not raw_desc:
        return ""

    if "Abstract:" in raw_desc:
        return raw_desc.split("Abstract:",1)[1].strip()

    return raw_desc.strip()

def fetch_and_store_arxiv(url: str = RSS_URL, db_path: str = DB_PATH):
    init_db(DB_PATH)

    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Academic-RSS-Collector/1.0)"}
    )

    with urllib.request.urlopen(req, timeout=30) as response:
        xml_data = response.read()  

    root = ET.fromstring(xml_data)
    items = root.findall("./channel/item")

    now_iso = datetime.now(timezone.utc).isoformat()
    records = []

    for item in items:
        guid = item.findtext("guid", default="").strip()
        title = " ".join(item.findtext("title", default="").split())
        link = item.findtext("link", default="").strip()
        pdf_link = link.replace("/abs/", "/pdf/") if "/abs/" in link else ""
        
        raw_desc = item.findtext("description", default="")
        abstract = " ".join(clean_abstract(raw_desc).split())

        authors = ", ".join(
            c.text.strip() for c in item.findall("dc:creator", NS) if c.text
        )
        categories = ", ".join(
            c.text.strip() for c in item.findall("category") if c.text
        )

        announce_type = item.findtext("arxiv:announce_type", default="", namespaces=NS).strip()
        pub_date = item.findtext("pubDate", default="").strip()
        arxiv_id = link.split("/abs/")[-1] if "/abs/" in link else ""

        records.append((
            guid, arxiv_id, title, link, pdf_link,
            abstract, authors, categories, announce_type, pub_date, now_iso
        ))

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.executemany("""
            INSERT OR IGNORE INTO papers(
                guid, arxiv_id, title, link, pdf_link,
                abstract, authors, categories, announce_type, pub_date, fetched_at
            )  VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)  
        """, records)
        inserted_count = cursor.rowcount
        conn.commit()

    print(f"Toplam okunan makale: {len(items)} | Veritabanına yeni eklenen: {inserted_count}")


if __name__ == "__main__":
    fetch_and_store_arxiv()