"""
Clasa principala a aplicatiei - gestioneaza navigarea intre ecrane
"""

import tkinter as tk
from src.config import COLORS, WINDOW_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT
from src.screens import (
    LoginScreen, DashboardScreen, BookListScreen,
    AddBookScreen, SearchScreen, HelpScreen
)


class App(tk.Tk):
    """
    Clasa principala a aplicatiei.
    Gestioneaza fereastra si navigarea intre ecrane.
    """
    
    def __init__(self):
        super().__init__()
        
        # Configurare fereastra
        self.title(WINDOW_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.configure(bg=COLORS["bg"])
        self.resizable(True, True)
        
        # Centreaza fereastra pe ecran
        self.center_window()
        
        # Container pentru ecrane
        self.container = tk.Frame(self, bg=COLORS["bg"])
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        # Dictionar cu toate ecranele
        self.screens = {}
        
        # Creaza toate ecranele
        screen_classes = {
            "login": LoginScreen,
            "dashboard": DashboardScreen,
            "book_list": BookListScreen,
            "add_book": AddBookScreen,
            "search": SearchScreen,
            "help": HelpScreen,
        }
        
        for name, ScreenClass in screen_classes.items():
            screen = ScreenClass(self.container, self)
            self.screens[name] = screen
            screen.grid(row=0, column=0, sticky="nsew")
        
        # Afiseaza ecranul de login
        self.show_screen("login")
        
        # Creaza meniul
        self.create_menu()
    
    def center_window(self):
        """Centreaza fereastra pe ecran"""
        self.update_idletasks()
        x = (self.winfo_screenwidth() - WINDOW_WIDTH) // 2
        y = (self.winfo_screenheight() - WINDOW_HEIGHT) // 2
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")
    
    def show_screen(self, screen_name):
        """Afiseaza un ecran specific"""
        screen = self.screens[screen_name]
        screen.tkraise()
        
        # Apeleaza metoda on_show daca exista
        if hasattr(screen, "on_show"):
            screen.on_show()
    
    def create_menu(self):
        """Creeaza bara de meniu"""
        menubar = tk.Menu(self)
        
        # Meniu Fisier
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Ecran Principal", command=lambda: self.show_screen("dashboard"))
        file_menu.add_separator()
        file_menu.add_command(label="Iesire", command=self.quit)
        menubar.add_cascade(label="Fisier", menu=file_menu)
        
        # Meniu Carti
        books_menu = tk.Menu(menubar, tearoff=0)
        books_menu.add_command(label="Lista Carti", command=lambda: self.show_screen("book_list"))
        books_menu.add_command(label="Adauga Carte", command=lambda: self.show_screen("add_book"))
        books_menu.add_command(label="Cautare", command=lambda: self.show_screen("search"))
        menubar.add_cascade(label="Carti", menu=books_menu)
        
        # Meniu Ajutor
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Ajutor", command=lambda: self.show_screen("help"))
        help_menu.add_command(label="Despre", command=self.show_about)
        menubar.add_cascade(label="Ajutor", menu=help_menu)
        
        self.config(menu=menubar)
    
    def show_about(self):
        """Afiseaza dialogul Despre"""
        from tkinter import messagebox
        messagebox.showinfo(
            "Despre",
            "Biblioteca Personala v1.0\n\n"
            "Aplicatie pentru gestionarea\n"
            "unei biblioteci personale.\n\n"
            "Proiect universitar - Python + Tkinter"
        )

