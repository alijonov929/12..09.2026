sonlar = []
nomlar = ["Birinchi", "Ikkinchi", "Uchinchi", "Tortinchi", "Beshinchi"]

for nom in nomlar:
    son = int(input(f"{nom} sonni kiriting: "))
    sonlar.append(son)
ortacha = sum(sonlar) / len(sonlar)
print("Royxat elementlarining o'rtacha qiymati:", ortacha)
eng_katta = max(sonlar)
eng_kichik = min(sonlar)
print("Royxat elementlarining eng katta qiymati:", eng_katta)
print("Royxat elementlarining eng kichik qiymati:", eng_kichik)
Value = [ortacha, eng_katta, eng_kichik]
print("Qiymatlar royxati", Value)