# Biblioteca Personala

Aplicație GUI în Python pentru gestionarea unei biblioteci personale.

## Cerințe

- Python 3.10+
- Tkinter (inclus în Python standard)

## Rulare

```bash
uv run python main.py
```

## Credențiale demo

- **Utilizator:** admin
- **Parola:** admin

## Structura Proiectului

```
biblioteca-personala/
├── main.py          # Punct de intrare
├── src/
│   ├── app.py       # Clasa principală App
│   ├── config.py    # Configurări (culori, fonturi)
│   ├── data.py      # Gestionare date
│   └── screens.py   # Cele 6 ecrane
└── pyproject.toml
```

## Ecrane

1. **Login** - Autentificare utilizator
2. **Dashboard** - Ecran principal cu statistici și navigare
3. **Lista Cărți** - Tabel cu toate cărțile
4. **Adaugă Carte** - Formular pentru carte nouă
5. **Căutare** - Căutare după titlu/autor
6. **Ajutor** - Informații despre utilizare

