# C_validues_oferta.py

# 10. Lexo të dhënat
emri = input("Emri: ").strip()
if len(emri) < 2:
    print("Gabim: Emri duhet të ketë të paktën 2 shkronja.")
    exit()

try:
    mosha = int(input("Mosha: "))
    if mosha < 10 or mosha > 99:
        print("Gabim: Mosha duhet të jetë në [10, 99].")
        exit()
    
    cmimi_baze = float(input("\nCmimi baze (Lek): "))
    if cmimi_baze <= 0:
        print("Gabim: Cmimi duhet të jetë më i madh se 0.")
        exit()
except ValueError:
    print("Gabim: Duhet të jepni numra të vlefshëm.")
    exit()

kupon = input("Ke kupon? (po/jo): ").lower().strip()

# 12. Llogarit zbritjet
zbritje_moshe = 0.10 if mosha < 18 or mosha >= 65 else 0
zbritje_kupon = 0.05 if kupon in ['po', 'yes', 'y'] else 0

# Shtese: Oferta rinore (opsional, SHTYJE MË TEJ)
zbritje_rinore = 0.03 if (mosha <= 23 and cmimi_baze >= 1000) else 0

# Totali i zbritjes
zbritje_totale_p = zbritje_moshe + zbritje_kupon + zbritje_rinore
vlera_zbritjes = round(cmimi_baze * zbritje_totale_p, 2)
pas_zbritjes = round(cmimi_baze - vlera_zbritjes, 2)

# TVSH dhe total
tvsh = round(pas_zbritjes * 0.15, 2)
totali = round(pas_zbritjes + tvsh, 2)

# 13. Printimi
print("-" * 30)
print(f"Klient: {emri} (mosha {mosha})")
print(f"Cmimi baze: {format(cmimi_baze, '.2f')} Lek")
print(f"Zbritje totale: {int(zbritje_totale_p * 100)}% (vlere: {format(vlera_zbritjes, '.2f')} Lek)")
print(f"Pas zbritjes: {format(pas_zbritjes, '.2f')} Lek")
print(f"TVSH (15%): {format(tvsh, '.2f')} Lek")
print(f"Totali: {format(totali, '.2f')} Lek")
