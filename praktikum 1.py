class Kendaraan:
    def __init__(self, merk):
        self.merk = merk

    def mulai_mesin(self):
        print(f"Mesin kendaraan {self.merk} dinyalakan.")

class Mobil(Kendaraan):
    def __init__(self, merk, warna):
        self.merk = merk
        self.warna = warna
        
    def info_mobil(self):
        print(f"Ini adalah mobil {self.merk} berwarna {self.warna}.")

if __name__ == "__main__":
    mobil_tesla = Mobil("Tesla Model S", "Merah")
    
    mobil_tesla.info_mobil()
    
    mobil_tesla.mulai_mesin()
    
    print(f"Merk mobil: {mobil_tesla.merk}")