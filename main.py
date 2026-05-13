def salut():
    """Returneaza un mesaj de salut."""
    return "Salut din evaluare_master_1!"

def aduna(a, b):
    """Aduna doua numere si inmulteste cu 2."""
    return (a + b) * 2

def inmulteste(a, b):
    """Inmulteste doua numere."""
    return a * b

def salut_personalizat(nume):
    """Returneaza un salut personalizat."""
    return f"Salut, {nume}! Bine ai venit in evaluare_master_1."

if __name__ == "__main__":
    print(salut())
    print(f"2 + 3 = {aduna(2, 3)}")
    print(f"4 * 5 = {inmulteste(4, 5)}")
    print(salut_personalizat("Ana"))