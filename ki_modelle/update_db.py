import sqlite3

data = [
    ("GPT-4o", "OpenAI", "Proprietär", "Multimodal", 2024, "Unbekannt", "128k", "API / Web", "Closed"),
    ("Gemini 2.0", "Google DeepMind", "Proprietär / Verschiedene", "Multimodal", 2024, "Unbekannt", "1M+", "API / Web", "Closed"),
    ("DALL-E 3", "OpenAI", "Proprietär (Nutzungsrecht für generierte Bilder)", "Bild", 2023, "Unbekannt", "N/A", "API / Web", "Closed"),
    ("Whisper", "OpenAI", "MIT License", "Audio (Speech-to-Text)", 2022, "1.55B (Large-v3)", "N/A", "Lokal / API", "Open Source"),
    ("Claude 3.5", "Anthropic", "Proprietär / Verschiedene", "LLM", 2024, "Unbekannt", "200k", "API / Web", "Closed"),
    ("DeepSeek-V3", "DeepSeek", "MIT / Proprietär (Kommerzielle Nutzung erlaubt)", "LLM", 2024, "671B (MoE)", "128k", "API / Web / Lokal", "Open Weights"),
    ("AudioCraft", "Meta AI", "CC-BY-NC (Nicht-kommerziell)", "Audio", 2023, "Diverse", "N/A", "Lokal", "Open Source"),
    ("Sora", "OpenAI", "Proprietär (Nutzungsrecht für generierte Bilder)", "Video", 2024, "Unbekannt", "N/A", "Web (Restricted)", "Closed"),
    ("Llama 3", "Meta AI", "Llama 3 Community License", "LLM", 2024, "8B / 70B / 405B", "8k / 128k", "Lokal / API", "Open Weights"),
    ("BERT", "Google", "Apache 2.0", "NLP (Encoder)", 2018, "110M / 340M", "512", "Lokal", "Open Source"),
    ("T5", "Google", "Apache 2.0", "NLP (Text-to-Text)", 2019, "60M - 11B", "512", "Lokal", "Open Source"),
    ("XLNet", "Google / Carnegie Mellon University", "Apache 2.0", "NLP", 2019, "110M / 340M", "N/A", "Lokal", "Open Source"),
    ("IBM Watson", "IBM", "Proprietär / Kommerziell", "AI Platform", 2011, "Variiert", "Variiert", "Cloud API", "Closed"),
    ("NVIDIA Omniverse", "NVIDIA", "Standard (kostenlos) / Enterprise (kommerziell)", "3D/Simulation", 2019, "N/A", "N/A", "Lokal / Cloud", "Closed"),
    ("Aleph Alpha Modelle", "Aleph Alpha", "Open Aleph License (Nicht-kommerziell)", "LLM", 2021, "Bis 300B (Luminous)", "Unbekannt", "API", "Closed"),
    ("DeepL Modelle", "DeepL", "Proprietär / Kommerziell", "Übersetzung", 2017, "Unbekannt", "N/A", "Web / API", "Closed"),
    ("Ideogram", "Ideogram", "Kommerzielle Nutzung erlaubt", "Bild", 2023, "Unbekannt", "N/A", "Web", "Closed"),
    ("Midjourney", "Midjourney", "Kommerziell (mit Abo) / CC-BY-NC (kostenlos)", "Bild", 2022, "Unbekannt", "N/A", "Discord / Web", "Closed"),
    ("FLUX", "Black Forest Labs", "Verschiedene (Apache 2.0, Non-Commercial, Proprietär)", "Bild", 2024, "12B", "N/A", "Lokal / API", "Open Weights"),
    ("Leonardo", "Leonardo.AI", "Kommerziell (mit Abo) / Kommerziell (eingeschränkt, kostenlos)", "Bild", 2022, "Variiert (Platform)", "N/A", "Web", "Closed"),
    ("Grok", "xAI", "Apache 2.0 / xAI Community License", "LLM", 2023, "314B (Grok-1)", "8k", "Lokal / API", "Open Weights")
]

try:
    conn = sqlite3.connect('ki_modelle.db')
    cursor = conn.cursor()
    
    # Optional: Check what was there before
    # cursor.execute("SELECT * FROM modelle")
    # print(f"Before: {len(cursor.fetchall())} rows")

    # Clear table and recreate with new schema
    cursor.execute("DROP TABLE IF EXISTS modelle")
    cursor.execute("""
        CREATE TABLE modelle (
            modell TEXT,
            hersteller TEXT,
            lizenz TEXT,
            typ TEXT,
            jahr INTEGER,
            parameter_anzahl TEXT,
            kontext_fenster TEXT,
            zugriffsart TEXT,
            offenheit TEXT
        )
    """)
    
    # Insert new data
    cursor.executemany("INSERT INTO modelle (modell, hersteller, lizenz, typ, jahr, parameter_anzahl, kontext_fenster, zugriffsart, offenheit) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", data)
    
    conn.commit()
    print(f"Successfully updated 'modelle' table. Total rows: {len(data)}")
    
except sqlite3.Error as e:
    print(f"An error occurred: {e}")
finally:
    if conn:
        conn.close()
