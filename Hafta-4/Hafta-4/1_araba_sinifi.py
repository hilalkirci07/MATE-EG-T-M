class Araba:
    def __init__(self,marka,model,yil):
        self.marka = marka 
        self.model = model
        self.yil = yil
    def bilgi_ver(self):
        print("Marka:", self.marka)
        print("Model:", self.model)
        print("Yıl:", self.yil)

araba1= Araba("BMW", "320i", 2022)
araba2= Araba("Mercedes", "C200", 2023)

araba1.bilgi_ver()
araba2.bilgi_ver()