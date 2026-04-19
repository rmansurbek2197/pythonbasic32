class SonGuruhlash:
    def __init__(self, sonlar):
        self.sonlar = sonlar
        self.musbat_sonlar = []
        self.manfiy_sonlar = []
        self.nol_sonlar = []

    def guruhlash(self):
        for son in self.sonlar:
            if son > 0:
                self.musbat_sonlar.append(son)
            elif son < 0:
                self.manfiy_sonlar.append(son)
            else:
                self.nol_sonlar.append(son)

    def print_guruh(self):
        print("Musbat sonlar:", self.musbat_sonlar)
        print("Manfiy sonlar:", self.manfiy_sonlar)
        print("Nol sonlar:", self.nol_sonlar)

def main():
    sonlar = [5, -2, 0, 3, -1, 0, 7, -8, 0, 9]
    guruh = SonGuruhlash(sonlar)
    guruh.guruhlash()
    guruh.print_guruh()

    sonlar2 = [10, -20, 0, 30, -40, 0, 50, -60, 0, 70]
    guruh2 = SonGuruhlash(sonlar2)
    guruh2.guruhlash()
    guruh2.print_guruh()

    sonlar3 = [100, -200, 0, 300, -400, 0, 500, -600, 0, 700]
    guruh3 = SonGuruhlash(sonlar3)
    guruh3.guruhlash()
    guruh3.print_guruh()

main()