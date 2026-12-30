import math 


class Isotop :
    def __init__(self, nama, waktu_paruh, satuan) : 
        if waktu_paruh <= 0 : 
                    raise ValueError(f"Nilai waktu_paruh harus > 0, diberikan {waktu_paruh}")
        self.nama = nama
        self.waktu_paruh = waktu_paruh
        self.satuan = satuan
        
    def lam(self) : 
        return (math.log(2)/self.waktu_paruh)
    
    def aktivitas(self, a0, t) : 
        if t < 0 :
            raise ValueError("Nilai t anda bernilai minus!")
        return a0 * math.exp(-1 * self.lam() * t)
    def waktu_untuk_fraksi(self, fraksi):
        if not fraksi > 0 or not fraksi <= 1 : 
            raise ValueError (f"Nilai Fraksi anda {fraksi} INVALID,")
        return (-1 * math.log(fraksi)) / self.lam()
    def __str__(self) :
        return f"{self.nama} (waktu paruh {self.waktu_paruh} {self.satuan})" 


cs = Isotop("Cs-137", 30, "tahun")
for f in (0, -0.5, 2, 1.5) : 
    try : 
        print(f, cs.waktu_untuk_fraksi(f))
    except ValueError as e  :
        print(f, "ditolak", e)
print(cs.waktu_untuk_fraksi(0.25))
print(cs)

#try : 
#    Isotop("rusak", 0, "tahun")
#except ValueError as e :
#    print("Ditolak:",e)

#print(cs.nama, cs.waktu_paruh, cs.satuan)
#print(cs.lam())
#print(cs.aktivitas(100, 10))