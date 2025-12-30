import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class KIModellApp:
    def __init__(self, root):
        self.root = root
        self.root.title("KI-Modelle Datenbank")
        self.root.geometry("1000x600")

        # Datenbank-Verbindung
        self.db_path = "ki_modelle.db"
        
        # Stile
        style = ttk.Style()
        style.theme_use('clam')

        # --- Filter-Bereich (Oben) ---
        filter_frame = ttk.LabelFrame(root, text="Suchkriterien", padding="10")
        filter_frame.pack(fill="x", padx=10, pady=5)

        # Grid-Konfiguration für Filter
        filter_frame.columnconfigure(1, weight=1)
        filter_frame.columnconfigure(3, weight=1)
        filter_frame.columnconfigure(5, weight=1)

        # Name Suche
        ttk.Label(filter_frame, text="Modell Name:").grid(row=0, column=0, sticky="w")
        self.entry_name = ttk.Entry(filter_frame)
        self.entry_name.grid(row=0, column=1, sticky="ew", padx=5)
        self.entry_name.bind("<Return>", lambda e: self.search())

        # Typ Filter
        ttk.Label(filter_frame, text="Typ:").grid(row=0, column=2, sticky="w")
        self.combo_typ = ttk.Combobox(filter_frame, state="readonly")
        self.combo_typ.grid(row=0, column=3, sticky="ew", padx=5)

        # Offenheit Filter
        ttk.Label(filter_frame, text="Offenheit:").grid(row=0, column=4, sticky="w")
        self.combo_offenheit = ttk.Combobox(filter_frame, state="readonly")
        self.combo_offenheit.grid(row=0, column=5, sticky="ew", padx=5)

        # Buttons
        btn_frame = ttk.Frame(filter_frame)
        btn_frame.grid(row=1, column=0, columnspan=6, pady=10)

        ttk.Button(btn_frame, text="Suchen 🔍", command=self.search).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Alle anzeigen / Reset", command=self.reset_filters).pack(side="left", padx=5)

        # --- Ergebnis-Tabelle (Mitte) ---
        tree_frame = ttk.Frame(root)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Scrollbars
        scroll_y = ttk.Scrollbar(tree_frame)
        scroll_y.pack(side="right", fill="y")
        
        scroll_x = ttk.Scrollbar(tree_frame, orient="horizontal")
        scroll_x.pack(side="bottom", fill="x")

        # Spalten definieren
        columns = ("modell", "hersteller", "typ", "jahr", "offenheit", "params", "kontext", "zugriff", "lizenz")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", 
                                 yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)

        # Spaltenüberschriften und Breiten
        headers = {
            "modell": "Modell Name",
            "hersteller": "Hersteller",
            "typ": "Typ",
            "jahr": "Jahr",
            "offenheit": "Status",
            "params": "Parameter",
            "kontext": "Kontext",
            "zugriff": "Zugriff",
            "lizenz": "Lizenz"
        }

        widths = {
            "modell": 150, "hersteller": 120, "typ": 100, "jahr": 50,
            "offenheit": 100, "params": 100, "kontext": 80, "zugriff": 100, "lizenz": 200
        }

        for col, text in headers.items():
            self.tree.heading(col, text=text, command=lambda c=col: self.sort_column(c, False))
            self.tree.column(col, width=widths[col], minwidth=50)

        self.tree.pack(fill="both", expand=True)

        # Initialisierung
        self.load_filter_options()
        self.search() # Lädt alle Daten beim Start

    def get_db_connection(self):
        return sqlite3.connect(self.db_path)

    def load_filter_options(self):
        """Lädt einzigartige Werte für die Dropdowns"""
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            
            # Typen laden
            cursor.execute("SELECT DISTINCT typ FROM modelle ORDER BY typ")
            types = [row[0] for row in cursor.fetchall() if row[0]]
            self.combo_typ['values'] = types
            
            # Offenheit laden
            cursor.execute("SELECT DISTINCT offenheit FROM modelle ORDER BY offenheit")
            openness = [row[0] for row in cursor.fetchall() if row[0]]
            self.combo_offenheit['values'] = openness
            
            conn.close()
        except Exception as e:
            messagebox.showerror("Fehler", f"Konnte Filteroptionen nicht laden: {e}")

    def search(self):
        """Führt die Suche basierend auf den Filtern aus"""
        name_filter = self.entry_name.get().strip()
        typ_filter = self.combo_typ.get()
        offenheit_filter = self.combo_offenheit.get()

        query = "SELECT modell, hersteller, typ, jahr, offenheit, parameter_anzahl, kontext_fenster, zugriffsart, lizenz FROM modelle WHERE 1=1"
        params = []

        if name_filter:
            query += " AND modell LIKE ?"
            params.append(f"%{name_filter}%")
        
        if typ_filter:
            query += " AND typ = ?"
            params.append(typ_filter)

        if offenheit_filter:
            query += " AND offenheit = ?"
            params.append(offenheit_filter)
            
        query += " ORDER BY jahr DESC, modell ASC"

        # Tabelle leeren
        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", "end", values=row)
                
            # Statusleiste update (optional, hier einfach print)
            # print(f"{len(rows)} Ergebnisse gefunden.")
            
            conn.close()
        except Exception as e:
            messagebox.showerror("Fehler", f"Datenbankfehler: {e}")

    def reset_filters(self):
        self.entry_name.delete(0, tk.END)
        self.combo_typ.set('')
        self.combo_offenheit.set('')
        self.search()

    def sort_column(self, col, reverse):
        """Sortiert die Tabelle bei Klick auf Überschrift"""
        l = [(self.tree.set(k, col), k) for k in self.tree.get_children('')]
        
        # Versuche numerisch zu sortieren, wenn möglich (für das Jahr)
        try:
            l.sort(key=lambda t: float(t[0]), reverse=reverse)
        except ValueError:
            l.sort(reverse=reverse)

        for index, (val, k) in enumerate(l):
            self.tree.move(k, '', index)

        self.tree.heading(col, command=lambda: self.sort_column(col, not reverse))

if __name__ == "__main__":
    root = tk.Tk()
    app = KIModellApp(root)
    root.mainloop()
