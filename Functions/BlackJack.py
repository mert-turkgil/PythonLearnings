import random

def kart_dagit():
    """Desteden rastgele bir kart döner."""
    kartlar = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(kartlar)

def skor_hesapla(kart_listesi):
    """Kartların toplam puanını hesaplar ve As (11) kuralını uygular."""
    # Blackjack durumu (As + 10 ve sadece 2 kart)
    if sum(kart_listesi) == 21 and len(kart_listesi) == 2:
        return 0
    
    # Eğer toplam 21'i geçerse ve elde As (11) varsa, As'ı 1 say
    if 11 in kart_listesi and sum(kart_listesi) > 21:
        kart_listesi.remove(11)
        kart_listesi.append(1)
        
    return sum(kart_listesi)

def karsilastir(kullanici_skoru, bilgisayar_skoru):
    """Final skorlarını karşılaştırıp sonucu döner."""
    if kullanici_skoru > 21 and bilgisayar_skoru > 21:
        return "İkiniz de 21'i geçtiniz. Kaybettin! 😤"
    if kullanici_skoru == bilgisayar_skoru:
        return "Berabere 🙃"
    elif bilgisayar_skoru == 0:
        return "Kaybettin, bilgisayar Blackjack yaptı! 😱"
    elif kullanici_skoru == 0:
        return "BLACKJACK! Kazandın! 😎"
    elif kullanici_skoru > 21:
        return "21'i geçtin. Kaybettin! 😭"
    elif bilgisayar_skoru > 21:
        return "Bilgisayar 21'i geçti. Kazandın! 😁"
    elif kullanici_skoru > bilgisayar_skoru:
        return "Daha yüksek skor. Kazandın! 😄"
    else:
        return "Daha düşük skor. Kaybettin! 😤"

def oyunu_baslat():
    kullanici_kartlari = []
    bilgisayar_kartlari = []
    oyun_bitti = False

    # Başlangıçta herkese 2 kart ver
    for _ in range(2):
        kullanici_kartlari.append(kart_dagit())
        bilgisayar_kartlari.append(kart_dagit())

    while not oyun_bitti:
        kullanici_skoru = skor_hesapla(kullanici_kartlari)
        bilgisayar_skoru = skor_hesapla(bilgisayar_kartlari)
        
        print(f"   Senin kartların: {kullanici_kartlari}, mevcut skor: {kullanici_skoru}")
        print(f"   Bilgisayarın ilk kartı: {bilgisayar_kartlari[0]}")

        if kullanici_skoru == 0 or bilgisayar_skoru == 0 or kullanici_skoru > 21:
            oyun_bitti = True
        else:
            devam_mi = input("Bir kart daha almak ister misin? 'e' veya 'h': ").lower()
            if devam_mi == 'e':
                kullanici_kartlari.append(kart_dagit())
            else:
                oyun_bitti = True

    # Bilgisayarın hamlesi (Strateji: 17 puana ulaşana kadar kart çeker)
    while bilgisayar_skoru != 0 and bilgisayar_skoru < 17:
        bilgisayar_kartlari.append(kart_dagit())
        bilgisayar_skoru = skor_hesapla(bilgisayar_kartlari)

    print(f"\n   Senin final elin: {kullanici_kartlari}, final skorun: {kullanici_skoru}")
    print(f"   Bilgisayarın final elin: {bilgisayar_kartlari}, final skorun: {bilgisayar_skoru}")
    print(karsilastir(kullanici_skoru, bilgisayar_skoru))

# Oyunu döngüye sok
while input("\nBlackjack oynamak ister misin? 'e' veya 'h': ") == 'e':
    oyunu_baslat()