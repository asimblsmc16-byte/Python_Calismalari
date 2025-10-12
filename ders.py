filmler=[]

for i in range(3):
 
 film=input(f" {i+1}. film adı:")
 filmler.append(film)

en_uzun=max(filmler, key=len)

print("En Uzun film adı:", en_uzun)
print("Favori Filmler:", filmler)

isimler = ["Ali","Ayşe","Mehmet"]

isim = input("Bir isim girin:")

if isim in isimler:
    {
    print("Zaten var.")
    }
else:
    print("Ekleniyor...")
    isimler.append(isim)
    print("Güncel Liste:",isimler)

sayilar = [10, 20, 30 ,40, 50]

toplam = sum(sayilar)

ortalama = toplam / len(sayilar)

print("Toplam", toplam)
print("Ortalama", ortalama)

cumle = input("Bir cümle girin:")

kelimeler = cumle.split()
kelimeler_ters = kelimeler[::-1]

print("Tek Sıralı Kelimeler:", kelimeler_ters)