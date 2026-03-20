# while True:
#     try:
#                   ////Cerem nota și o transformăm în număr cu zecimale (float)
#         nota = float(input("Introdu nota la examen (1-10): "))
#                        ////# Verificăm dacă nota este validă
#         if 0 <= nota <= 10:
#                        ////# Dacă nota e validă, ieșim din buclă
#             break
#         else:
#             print("Eroare: Nota trebuie să fie între 0 și 10. Mai încearcă o dată.")
#     except ValueError:
#                    ////# Dacă introduc un  text în loc de cifre, sa mi apara eroarea asta
#         print("Eroare: Te rugăm să introduci un număr valid.")
# if nota >= 9:
#     print("Calificativ: Excelent")
# elif nota >= 7:
#     print("Calificativ: Bine")
# elif nota >= 5:
#     print("Calificativ: Suficient")
# else:
#     print("Calificativ: Reexaminare")
    
    
    
#     import random
#             ////Vreau un nr aleatoriu
# numar_secret = random.randint(1, 50)
# incercari = 0
# print("Ghicește numărul (1-50):")
# while True:
#     guess = int(input("> "))
#     incercari += 1
#     if guess < numar_secret:
#         print("Numărul este mai mare!")
#     elif guess > numar_secret:
#         print("Numărul este mai mic!")
#     else:
#         print(f"Felicitări! Ai ghicit numărul în {incercari} încercări.")
#         break
     
     
     
        
    #////////// Creez o lista de orașe
# orase = ["București", "Cluj-Napoca", "Timișoara", "Iași"]
 # Parcurg lista folosind enumerate()
# for index, oras in enumerate(orase, start=1):
#     print(f"{index}. {oras}") 
        
        
        
        
        
                   #/// Generăm numărul aleatoriu
# import random
# numar_secret = random.randint(1, 50)
# incercari = 0
# print("Ghicește numărul (1-50):")
# while True:
#     guess = int(input("> "))
#     incercari += 1
#     if guess < numar_secret:
#         print("Numărul este mai mare!")
#     elif guess > numar_secret:
#         print("Numărul este mai mic!")
#     else:
#         print(f"Felicitări! Ai ghicit numărul în {incercari} încercări.")
#         break
    
    
#     #           ////Liste de cuvinte pozitive și negative
# pozitive = ["bine", "frumos", "super", "excelent", "minunat"]
# negative = ["urât", "prost", "groaznic", "dezamăgitor"]
# comentariu = input("Introduceți un comentariu: ").lower()
# if any(cuvant in comentariu for cuvant in pozitive):
#     print("Comentariu pozitiv!")
# elif any(cuvant in comentariu for cuvant in negative):
#     print("Comentariu negativ!")
# else:
#     print("Comentariu neutru.")



#              /////jocul piatra foarfeca hartie 
# def castigator(j1, j2):
#     if j1 == j2:
#         return "egal"
#     if (j1 == "piatra" and j2 == "foarfeca") or \
#        (j1 == "foarfeca" and j2 == "hartie") or \
#        (j1 == "hartie" and j2 == "piatra"):
#         return "jucator1"
#     else:
#         return "jucator2"
# while True:
#     print("\n--- Joc: Piatra - Hartie - Foarfeca ---")
#     print("Alege: piatra / hartie / foarfeca")
#     j1 = input("Jucător 1 alege: ").lower()
#     j2 = input("Jucător 2 alege: ").lower()
#     rezultat = castigator(j1, j2)
#     if rezultat == "egal":
#         print("Egalitate!")
#     elif rezultat == "jucator1":
#         print(" Jucător 1 a câștigat!")
#     else:
#         print("Jucător 2 a câștigat!")
#     again = input("joci iar ? (da/nu): ").lower()
#     if again != "da":
#         print("finish!")
#         break
    
    
    
    # args-arguumente cu suma
    #kwargs-argumente cu valoridef valori
    
    
# def suma(*args):
#     return sum(args)
# print(suma(1, 2, 3, 4))
# args = (1, 2, 3, 4)
# print(suma(*args))   

# def afisare(**kwargs):
#     print(kwargs)
# afisare(nume="Donisan", varsta=21, oras="Sibiu")


#                   #vreau sa generez o factura da sa mi apara si date(asta e tot din lab 2 e prbolema 2 uita te peste ele mai bine acasa )
# def factura(client , **produse):
#     print(f"Factura pentru clientul: {client}")
#     print("-" * 30)
#     total = 0
#     for produs, pret in produse.items():
#         print(f"{produs}: {pret} lei")
#         total += pret
#     print("-" * 30)
#     print(f"Total de plată: {total} lei")
# # Exemplu de apelare:
# factura(
#     "Ionela",
#     piept_de_pui=15,
#     ovaz=7,
#     legume=20,
#     fructe=22
# )


# Scrieți o funcție care normalizează datele dintr-o listă într-un interval [0,1].
# Funcția trebuie să accepte o listă de numere și să returneze lista normalizată.
# Testați funcția pe un set de date aleator.
# def normalize_data(data):
#     min_val = min(data)
#     max_val = max(data)
#     return [(x - min_val) / (max_val - min_val) for x in data]
# # Testare funcție
# data = [10, 20, 30, 40, 50]
# normalized_data = normalize_data(data)
# print(normalized_data)



#          ////sortez o lista de tupluri dupa al doilea element
# a = [(0, 2), (4, 3), (9, 9), (10, -1)]
# sorted_a = sorted(a, key=lambda x: x[1])
# print(sorted_a)


              #///filtrez numerele pare și impare dintr-o listă folosind funcția filter și lambda
# orig_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_list = list(filter(lambda x: x % 2 == 0, orig_list))
# odd_list = list(filter(lambda x: x % 2 != 0, orig_list))
# print("Numere pare:", even_list)
# print("Numere impare:", odd_list)
#//////////////////////////////////////////////////////////////////////////
#toate exercitiile facute aici sunt din indrumarul de laborator pagina 21-22 posibil si 23)