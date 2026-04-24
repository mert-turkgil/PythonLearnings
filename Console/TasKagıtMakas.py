import random

# randomSayi = random.randint(1,10)
# print(randomSayi)
randomPara = random.randint(0,1)
if randomPara == 0:
    print("Yazı")
if randomPara == 1:
    print("Tura")
    
Secenek=["Tas","Kagıt","Makas"]
Secenek[0]="TAŞ"
Secenek[1]="KAĞIT"
Secenek[2]="MAKAS"

RandomSecenek = random.randint(0,2)

opsiyon = Secenek[RandomSecenek]
Kullanici = input("Taş, Kağıt, Makas? /").upper()
print(Kullanici)
print(opsiyon)

if Kullanici == opsiyon:
    print("Berabere!")
elif Kullanici == "TAŞ":
    if opsiyon == "MAKAS":
        print("Kazandın! Taş makası kırar.")
    else:
        print("Kaybettin! Kağıt taşı sarar.")
elif Kullanici == "KAĞIT":
    if opsiyon == "TAŞ":
        print("Kazandın! Kağıt taşı sarar.")
    else:
        print("Kaybettin! Makas kağıdı keser.")
elif Kullanici == "MAKAS":
    if opsiyon == "KAĞIT":
        print("Kazandın! Makas kağıdı keser.")
    else:
        print("Kaybettin! Taş makası kırar.")
else:
    print("Geçersiz bir seçim yaptın, lütfen Taş, Kağıt veya Makas yaz!")