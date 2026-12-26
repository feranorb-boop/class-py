class Kitob:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi

class oquvchi:
    def __init__(self, ism, familya, sinf):
        self.ism = ism
        self.familya = familya
        self.sinf = sinf

    def kitob_olish(self, kitob):
        print(f"{self.ism} {self.familya} - {self.sinf} - Olgan kitobi: {kitob.nomi}")

kitob1 = Kitob("Sariq devni minib", "Xudoyberdi To'xtaboyev")
kitob2 = Kitob("Besh bolali yigitcha", "Xudoyberdi To'xtaboyev")
kitob3 = Kitob("python dasturlash", "John doe")

oquvchi1 = oquvchi("Abdulloh",  "Kadirov", "7E sinf")
oquvchi2 = oquvchi("Abdulaziz", "Ma'rupov", "7b sinf")
oquvchi3 = oquvchi("Nabijon", "Alijonov", "6A sinf")

oquvchi1.kitob_olish(kitob1)
oquvchi2.kitob_olish(kitob2)
oquvchi3.kitob_olish(kitob3)
            