alfabe = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Şifrelemek için 'encode', çözmek için 'decode' yazın:\n").lower()
text = input("Mesajınızı yazın:\n").lower()
shift = int(input("Kaydırma sayısını yazın:\n"))

def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    
    if encode_or_decode == "decode":
        shift_amount *= -1
        
    for letter in original_text:
        if letter in alfabe:
            
            current_position = alfabe.index(letter)
            
            
            new_position = (current_position + shift_amount) % 26
            
            output_text += alfabe[new_position]
        else:
            
            output_text += letter
            
    print(f"Sonuç: {output_text}")

# Fonksiyonu çağırıyoruz
caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)