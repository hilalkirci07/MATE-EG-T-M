class BankaHesabi:
    def __init__(self, hesap_sahibi, bakiye=0):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye 

    def para_yatir(self, miktar):
        self.bakiye = self.bakiye + miktar 
        print("Güncel bakiye:", self.bakiye)

    def para_cek(self, miktar):
        if self.bakiye >= miktar: 
            self.bakiye = self.bakiye - miktar 
            print("Güncel bakiye:", self.bakiye)
        else:
            print("Yetersiz bakiye!")

hesap1 = BankaHesabi("Hilal")

hesap1.para_yatir(1000)
hesap1.para_cek(300)
hesap1.para_cek(1000)