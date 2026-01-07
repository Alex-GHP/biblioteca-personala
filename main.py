#!/usr/bin/env python3
"""
BIBLIOTECA PERSONALA - Aplicatie GUI Python
============================================

Proiect universitar - Gestionarea unei biblioteci personale

Autor: Student Exemplu
Grupa: 123

Tehnologii utilizate:
- Python 3
- Tkinter (GUI)

Structura aplicatiei:
- 6 ecrane: Login, Dashboard, Lista Carti, Adaugare, Cautare, Ajutor
- Navigare prin butoane si meniu
- Tema personalizata (culori, fonturi)
"""

from src.app import App


def main():
    """Punctul de intrare in aplicatie"""
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
