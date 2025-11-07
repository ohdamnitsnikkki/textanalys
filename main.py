# Skapa en oändlig loop

while True:
    # Ta in em mening från avnändaren
    mening = input("Skriv en mening med minst två ord: ")

    # Dela upp meningen i en lista
    ord_lista = mening.split()

    # Räkna antalet ord 
    antal_ord = len(ord_lista)

    # Kontrollera att meningen har minst två ord
    if antal_ord < 2:
        print("Fel, du behöver skriva minst två ord.")

    else:
        # Avsluta loopen när inmatningen är korrekt
        break

print(f"\nAntal ord i meningen: {antal_ord}")
