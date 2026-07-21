parol = input("Parolni kiriting: ")
if len(parol)>8:
    if parol.isalnum():
        print("Parol qabul qilindi!")
    else:
        print("Parol faqat harf va raqamlardan iborat bo'lishi kerak!")
else:
    print("Parol 8 ta belgidan ko'p bo'lishi kerak!")
