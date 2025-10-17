# B_logjike_filtra.py

# 4. Lexo moshen dhe kartën
mosha = int(input("Mosha: "))
karte = input("Ke karte studenti? (po/jo): ").lower().strip()

# 6. Lexo buxhetin dhe cmimin
buxheti = float(input("Buxheti (Lek): "))
cmimi = float(input("Cmimi (Lek): "))

# 5. Zbritje lejohet?
zbritje = (mosha < 18) or (mosha >= 65) or (karte == 'po')

# 7. Blerja e mundur?
blerje_mundshme = buxheti >= cmimi

# 8. Oferta speciale
oferta_speciale = (500 <= cmimi <= 2000) and (16 <= mosha <= 25)

# 9. Printimi
print("Zbritje e lejuar:", "PO" if zbritje else "JO")
print("Blerja e mundur:", "PO" if blerje_mundshme else "JO")
print("Oferta speciale:", "PO" if oferta_speciale else "JO")
