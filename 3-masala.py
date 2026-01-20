import os
os.system("cls")  
books = [
    ("O'tkan kunlar", "Roman"),
    ("Mehrobdan chayon", "Roman"),
    ("Shum bola", "Povest"),
    ("Alkimyogar", "Roman"),
    ("Boy va kambag'al", "Hikoya"),
    ("Urush va tinchlik", "Roman"),
    ("Kecha va kunduz", "Roman"),
    ("Yulduzli tunlar", "Povest"),
    ("Qorako'z Majnun", "Hikoya"),
    ("Qalb ko'zi", "Hikoya")
]

def group_books_by_genre(books):
    natija = {}  

    for kitob_nomi, janr in books:
        if janr not in natija:
            natija[janr] = []  
        natija[janr].append(kitob_nomi)  

    return natija

grouped_books = group_books_by_genre(books)
for janr, kitoblar in grouped_books.items():
    print(f"{janr}:")
    for kitob in kitoblar:
        print(f"  - {kitob}")
    print()  
