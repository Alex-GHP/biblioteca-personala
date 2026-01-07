"""
Modulul cu ecranele aplicatiei - 6 ecrane principale
"""

import tkinter as tk
from tkinter import ttk, messagebox
from src.config import COLORS, FONTS, WINDOW_TITLE
from src.data import data_manager


class BaseScreen(tk.Frame):
    """Clasa de baza pentru toate ecranele"""
    
    def __init__(self, parent, controller):
        super().__init__(parent, bg=COLORS["bg"])
        self.controller = controller
        self.setup_ui()
    
    def setup_ui(self):
        """Metoda abstracta - implementata in subclase"""
        pass
    
    def create_button(self, parent, text, command, accent=False):
        """Creeaza un buton stilizat"""
        bg = COLORS["accent"] if accent else COLORS["bg_light"]
        btn = tk.Button(
            parent, text=text, command=command,
            bg=bg, fg=COLORS["text"], font=FONTS["button"],
            relief="flat", cursor="hand2", padx=20, pady=8
        )
        return btn


# =============================================================================
# ECRAN 1: LOGIN
# =============================================================================
class LoginScreen(BaseScreen):
    """Ecranul de autentificare"""
    
    def setup_ui(self):
        # Container central
        frame = tk.Frame(self, bg=COLORS["bg"])
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Titlu
        tk.Label(
            frame, text="Autentificare", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["accent"]
        ).pack(pady=20)
        
        # Username
        tk.Label(
            frame, text="Utilizator:", font=FONTS["body"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(anchor="w")
        
        self.username_entry = tk.Entry(
            frame, font=FONTS["body"], bg=COLORS["input_bg"],
            fg=COLORS["text"], insertbackground=COLORS["text"], width=30
        )
        self.username_entry.pack(pady=(0, 15), ipady=5)
        
        # Parola
        tk.Label(
            frame, text="Parola:", font=FONTS["body"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(anchor="w")
        
        self.password_entry = tk.Entry(
            frame, font=FONTS["body"], bg=COLORS["input_bg"],
            fg=COLORS["text"], insertbackground=COLORS["text"],
            width=30, show="*"
        )
        self.password_entry.pack(pady=(0, 20), ipady=5)
        
        # Buton login
        self.create_button(
            frame, "Autentificare", self.do_login, accent=True
        ).pack(pady=10)
        
        # Hint
        tk.Label(
            frame, text="(Credentiale demo: admin / admin)",
            font=FONTS["small"], bg=COLORS["bg"], fg=COLORS["text_dim"]
        ).pack(pady=20)
    
    def do_login(self):
        """Proceseaza autentificarea"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if data_manager.login(username, password):
            self.controller.show_screen("dashboard")
        else:
            messagebox.showerror("Eroare", "Credentiale invalide!")


# =============================================================================
# ECRAN 2: DASHBOARD (ECRAN PRINCIPAL)
# =============================================================================
class DashboardScreen(BaseScreen):
    """Ecranul principal - dashboard"""
    
    def setup_ui(self):
        # Titlu
        tk.Label(
            self, text="Biblioteca Personala", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(pady=30)
        
        # Statistici
        stats_frame = tk.Frame(self, bg=COLORS["bg_light"], padx=30, pady=20)
        stats_frame.pack(pady=20)
        
        self.stats_label = tk.Label(
            stats_frame, text="", font=FONTS["heading"],
            bg=COLORS["bg_light"], fg=COLORS["success"]
        )
        self.stats_label.pack()
        
        # Meniu butoane
        buttons_frame = tk.Frame(self, bg=COLORS["bg"])
        buttons_frame.pack(pady=30)
        
        buttons = [
            ("Lista Carti", "book_list"),
            ("Adauga Carte", "add_book"),
            ("Cautare", "search"),
            ("Ajutor", "help"),
        ]
        
        for text, screen in buttons:
            btn = self.create_button(
                buttons_frame, text, 
                lambda s=screen: self.controller.show_screen(s)
            )
            btn.pack(pady=8, fill="x")
        
        # Buton delogare
        self.create_button(
            self, "Delogare", self.do_logout, accent=True
        ).pack(side="bottom", pady=30)
    
    def do_logout(self):
        """Delogare si revenire la login"""
        data_manager.logout()
        self.controller.show_screen("login")
    
    def on_show(self):
        """Actualizare statistici la afisare"""
        count = len(data_manager.get_all_books())
        self.stats_label.config(text=f"Total carti in biblioteca: {count}")


# =============================================================================
# ECRAN 3: LISTA CARTI (TABEL/GRID)
# =============================================================================
class BookListScreen(BaseScreen):
    """Ecranul cu lista de carti - tabel"""
    
    def setup_ui(self):
        # Titlu
        tk.Label(
            self, text="Lista Carti", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(pady=20)
        
        # Tabel cu carti
        columns = ("ID", "Titlu", "Autor", "An", "Gen")
        
        style = ttk.Style()
        style.configure("Treeview", 
            background=COLORS["bg_light"],
            foreground=COLORS["text"],
            fieldbackground=COLORS["bg_light"],
            font=FONTS["body"]
        )
        style.configure("Treeview.Heading",
            background=COLORS["accent"],
            foreground=COLORS["text"],
            font=FONTS["button"]
        )
        
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100 if col == "ID" else 150)
        
        self.tree.pack(pady=20, padx=40, fill="both", expand=True)
        
        # Butoane
        btn_frame = tk.Frame(self, bg=COLORS["bg"])
        btn_frame.pack(pady=10)
        
        self.create_button(btn_frame, "Sterge Selectia", self.delete_selected).pack(side="left", padx=5)
        self.create_button(btn_frame, "Reincarca", self.load_books).pack(side="left", padx=5)
        self.create_button(btn_frame, "<- Inapoi", lambda: self.controller.show_screen("dashboard")).pack(side="left", padx=5)
    
    def on_show(self):
        """Incarca datele la afisare"""
        self.load_books()
    
    def load_books(self):
        """Incarca cartile in tabel"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for book in data_manager.get_all_books():
            self.tree.insert("", "end", values=(
                book["id"], book["title"], book["author"],
                book["year"], book["genre"]
            ))
    
    def delete_selected(self):
        """Sterge cartea selectata"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Atentie", "Selecteaza o carte!")
            return
        
        item = self.tree.item(selection[0])
        book_id = item["values"][0]
        
        if messagebox.askyesno("Confirmare", "Stergi aceasta carte?"):
            data_manager.delete_book(book_id)
            self.load_books()


# =============================================================================
# ECRAN 4: ADAUGARE CARTE (FORMULAR)
# =============================================================================
class AddBookScreen(BaseScreen):
    """Ecranul de adaugare carte - formular"""
    
    def setup_ui(self):
        # Titlu
        tk.Label(
            self, text="Adauga Carte Noua", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(pady=20)
        
        # Formular
        form_frame = tk.Frame(self, bg=COLORS["bg"])
        form_frame.pack(pady=20)
        
        fields = [
            ("Titlu:", "title"),
            ("Autor:", "author"),
            ("An:", "year"),
            ("Gen:", "genre"),
        ]
        
        self.entries = {}
        
        for label_text, field_name in fields:
            row = tk.Frame(form_frame, bg=COLORS["bg"])
            row.pack(fill="x", pady=8)
            
            tk.Label(
                row, text=label_text, font=FONTS["body"],
                bg=COLORS["bg"], fg=COLORS["text"], width=10, anchor="e"
            ).pack(side="left", padx=(0, 10))
            
            entry = tk.Entry(
                row, font=FONTS["body"], bg=COLORS["input_bg"],
                fg=COLORS["text"], insertbackground=COLORS["text"], width=35
            )
            entry.pack(side="left", ipady=5)
            self.entries[field_name] = entry
        
        # Butoane
        btn_frame = tk.Frame(self, bg=COLORS["bg"])
        btn_frame.pack(pady=30)
        
        self.create_button(btn_frame, "Salveaza", self.save_book, accent=True).pack(side="left", padx=10)
        self.create_button(btn_frame, "<- Inapoi", lambda: self.controller.show_screen("dashboard")).pack(side="left", padx=10)
    
    def save_book(self):
        """Salveaza cartea noua"""
        title = self.entries["title"].get().strip()
        author = self.entries["author"].get().strip()
        year = self.entries["year"].get().strip()
        genre = self.entries["genre"].get().strip()
        
        if not all([title, author, year, genre]):
            messagebox.showerror("Eroare", "Completeaza toate campurile!")
            return
        
        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("Eroare", "Anul trebuie sa fie un numar!")
            return
        
        data_manager.add_book(title, author, year, genre)
        messagebox.showinfo("Succes", f"Cartea '{title}' a fost adaugata!")
        
        # Curata formularul
        for entry in self.entries.values():
            entry.delete(0, tk.END)


# =============================================================================
# ECRAN 5: CAUTARE
# =============================================================================
class SearchScreen(BaseScreen):
    """Ecranul de cautare carti"""
    
    def setup_ui(self):
        # Titlu
        tk.Label(
            self, text="Cautare Carti", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(pady=20)
        
        # Camp cautare
        search_frame = tk.Frame(self, bg=COLORS["bg"])
        search_frame.pack(pady=10)
        
        self.search_entry = tk.Entry(
            search_frame, font=FONTS["body"], bg=COLORS["input_bg"],
            fg=COLORS["text"], insertbackground=COLORS["text"], width=40
        )
        self.search_entry.pack(side="left", ipady=5, padx=(0, 10))
        
        self.create_button(search_frame, "Cauta", self.do_search).pack(side="left")
        
        # Lista rezultate
        self.results_frame = tk.Frame(self, bg=COLORS["bg"])
        self.results_frame.pack(pady=20, fill="both", expand=True)
        
        self.results_listbox = tk.Listbox(
            self.results_frame, font=FONTS["body"],
            bg=COLORS["bg_light"], fg=COLORS["text"],
            selectbackground=COLORS["accent"], height=10, width=60
        )
        self.results_listbox.pack(pady=10)
        
        # Buton inapoi
        self.create_button(
            self, "<- Inapoi", lambda: self.controller.show_screen("dashboard")
        ).pack(pady=20)
    
    def do_search(self):
        """Executa cautarea"""
        query = self.search_entry.get().strip()
        
        self.results_listbox.delete(0, tk.END)
        
        if not query:
            results = data_manager.get_all_books()
        else:
            results = data_manager.search_books(query)
        
        if not results:
            self.results_listbox.insert(tk.END, "Niciun rezultat gasit.")
        else:
            for book in results:
                text = f"{book['title']} - {book['author']} ({book['year']})"
                self.results_listbox.insert(tk.END, text)


# =============================================================================
# ECRAN 6: AJUTOR
# =============================================================================
class HelpScreen(BaseScreen):
    """Ecranul de ajutor"""
    
    def setup_ui(self):
        # Titlu
        tk.Label(
            self, text="Ajutor & Informatii", font=FONTS["title"],
            bg=COLORS["bg"], fg=COLORS["text"]
        ).pack(pady=20)
        
        # Continut help
        help_text = """
        BIBLIOTECA PERSONALA - Ghid de utilizare
        =========================================
        
        [Lista Carti]
           Vizualizeaza toate cartile din biblioteca.
           Poti sterge carti selectandu-le si apasand 'Sterge'.
        
        [Adauga Carte]
           Completeaza formularul pentru a adauga o carte noua.
           Toate campurile sunt obligatorii.
        
        [Cautare]
           Cauta carti dupa titlu sau autor.
           Lasa campul gol pentru a vedea toate cartile.
        
        =========================================
        
        Dezvoltat pentru proiect universitar.
        Tehnologii: Python + Tkinter
        """
        
        text_widget = tk.Text(
            self, font=FONTS["body"], bg=COLORS["bg_light"],
            fg=COLORS["text"], width=60, height=18,
            relief="flat", padx=20, pady=20
        )
        text_widget.insert("1.0", help_text)
        text_widget.config(state="disabled")
        text_widget.pack(pady=20)
        
        # Buton inapoi
        self.create_button(
            self, "<- Inapoi", lambda: self.controller.show_screen("dashboard")
        ).pack(pady=20)

