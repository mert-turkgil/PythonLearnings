import random

# Oyunun görsel aşamaları
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

word_list = ["elektronik", "yazilim", "python", "bilgisayar", "algoritma"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

lives = 6
end_of_game = False

# Boş alanları (tireleri) oluştur
display = []
for _ in range(word_length):
    display.append("_")

print("Adam Asmaca Oyununa Hoşgeldin!")
print(f"Kelime: {' '.join(display)}")

while not end_of_game:
    guess = input("\nBir harf tahmin et: ").lower()

    # 1. KONTROL: Zaten girilmiş bir harf mi?
    if guess in display:
        print(f"'{guess}' harfini zaten buldun, başka bir harf dene!")
        continue # Döngünün başına dön, aşağıdakileri çalıştırma

    # 2. İŞLEM: Harfi yerleştir
    harf_bulundu = False
    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter
            harf_bulundu = True

    # 3. KONTROL: Yanlış tahmin mi?
    if not harf_bulundu:
        lives -= 1
        print(f"Maalesef '{guess}' harfi yok. Kalan can: {lives}")
        if lives == 0:
            end_of_game = True
            print(f"\nKAYBETTİN! Kelime şuydu: {chosen_word}")

    # Durumu ekrana bas
    print(f"\nŞu anki durum: {' '.join(display)}")
    print(stages[lives])

    # 4. KONTROL: Kazanma durumu
    if "_" not in display:
        end_of_game = True
        print("\nTEBRİKLER, KAZANDIN!")

    # Güncel durumu ekrana bas
    print(f"{' '.join(display)}")

    # Galibiyet kontrolü
    if "_" not in display:
        end_of_game = True
        print("\nTebrikler, kazandın! Kelimeyi kurtardın.")

    # Asmaca görselini yazdır (can sayısına göre sondan başa doğru)
    print(stages[lives])