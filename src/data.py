"""
Modul de gestionare a datelor - stocheaza cartile in memorie
"""

class DataManager:
    """Clasa pentru gestionarea datelor aplicatiei"""
    
    def __init__(self):
        # Lista de carti - fiecare carte e un dictionar
        self.books = [
            {"id": 1, "title": "1984", "author": "George Orwell", "year": 1949, "genre": "Fictiune"},
            {"id": 2, "title": "Dune", "author": "Frank Herbert", "year": 1965, "genre": "SF"},
            {"id": 3, "title": "Maitreyi", "author": "Mircea Eliade", "year": 1933, "genre": "Roman"},
        ]
        self.next_id = 4
        
        # Utilizator curent
        self.current_user = None
    
    def get_all_books(self):
        """Returneaza toate cartile"""
        return self.books.copy()
    
    def add_book(self, title, author, year, genre):
        """Adauga o carte noua"""
        book = {
            "id": self.next_id,
            "title": title,
            "author": author,
            "year": year,
            "genre": genre
        }
        self.books.append(book)
        self.next_id += 1
        return book
    
    def delete_book(self, book_id):
        """Sterge o carte dupa ID"""
        self.books = [b for b in self.books if b["id"] != book_id]
    
    def search_books(self, query):
        """Cauta carti dupa titlu sau autor"""
        query = query.lower()
        return [b for b in self.books 
                if query in b["title"].lower() or query in b["author"].lower()]
    
    def login(self, username, password):
        """Autentificare simpla (demo)"""
        # Credentiale demo: admin/admin
        if username == "admin" and password == "admin":
            self.current_user = username
            return True
        return False
    
    def logout(self):
        """Delogare"""
        self.current_user = None


# Instanta globala
data_manager = DataManager()

