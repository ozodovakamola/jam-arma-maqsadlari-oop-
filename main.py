class Maqsad:
    def __init__(self, nomi, narxi, oylik_jamgarma):
        self.nomi = nomi
        self.narxi = narxi
        self.oylik_jamgarma = oylik_jamgarma

    def hisobla(self):
        oy = self.narxi // self.oylik_jamgarma
        if self.narxi % self.oylik_jamgarma != 0:
            oy += 1
        return oy

    def chiqar(self):
        print("Maqsad:", self.nomi)
        print("Narxi:", self.narxi, "so'm")
        print("Oylik jamg'arma:", self.oylik_jamgarma, "so'm")
        print("Maqsadga yetish uchun:", self.hisobla(), "oy kerak")


print("=== JAMG'ARMA MAQSADLARI ===")

nomi = input("Jamg'arma maqsadini kiriting: ")
narxi = int(input("Maqsad narxini kiriting: "))
oylik = int(input("Har oy qancha pul yig'asiz: "))

if narxi <= 0 or oylik <= 0:
    print("Xato! Qiymatlar 0 dan katta bo'lishi kerak.")
else:
    maqsad = Maqsad(nomi, narxi, oylik)
    maqsad.chiqar()
  
