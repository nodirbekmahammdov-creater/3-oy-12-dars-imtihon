import datetime
now_year = datetime.datetime.today().year
tgyil = int(input("Tugulgan yiingizni kiriting: "))
if tgyil<=1900 or tgyil>=2026:
    raise ValueError("Xato yil kiritingiz!")
else: 
    print(f"Yoshingiz: {now_year - tgyil}")
