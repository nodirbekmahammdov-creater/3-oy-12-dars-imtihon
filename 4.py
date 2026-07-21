shaharlar = {
    "TOS": "Toshkent",
    "SAM": "Samarqand",
    "BUX": "Buxoro",
    "NAM": "Namangan",
    "AND": "Andijon"
}
kod = input("Shahar kodini kiriting:").upper()
if kod in shaharlar:
     print(f"{kod}: {shaharlar[kod]}")
