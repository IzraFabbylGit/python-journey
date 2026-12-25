import csv
import math

# Fungsi pertama 

def baca_data(path) :
    with open(path, "r", encoding="utf-8", newline="") as f:
        pembaca = csv.DictReader(f)
        valid = []
        dilewati = []
        for baris in pembaca : 
            try : 
                kapasitas = float(baris["kapasitas_mw"])
                produksi = float(baris["produksi_gwh"])
            except (ValueError, TypeError): 
                dilewati.append(baris["nama"])
                continue
            if not math.isfinite(kapasitas) or kapasitas <= 0 or not math.isfinite(produksi) or produksi < 0:
                dilewati.append(baris["nama"])
                continue
            valid.append({"nama" : baris["nama"], 
                        "jenis" : baris["jenis"], 
                        "kapasitas" : kapasitas, 
                        "produksi" : produksi} 
                        )         
        return valid, dilewati


def ringkas (valid) :
    t_kapasitas = sum(d["kapasitas"] for d in valid)
    t_produksi = sum(d["produksi"] for d in valid)
    prod_jenis = {}
    for p in valid :
        jenis = p["jenis"]
        if jenis in prod_jenis :
            prod_jenis[jenis] += p["produksi"] 
        else : 
            prod_jenis[jenis] = p["produksi"]
    return t_kapasitas, t_produksi, prod_jenis



def cetak_laporan (valid, dilewati, t_kapasitas, t_produksi, prod_jenis):
    print("RINGKASAN")
    print(f"Baris dibaca : {len(valid) + len(dilewati)}")
    print(f"Valid : {len(valid)}")
    print(f"Dilewati : {len(dilewati)} ({', '.join(dilewati)})")
    print(f"Total Kapasitas : {t_kapasitas:.1f} MW")
    print(f"Total Produksi : {t_produksi:.1f} GWh")
    print()
    
    print("PRODUKSI PER JENIS")
    urut = sorted(prod_jenis.items(), key = lambda item: item [1], reverse = True)
    for jenis, nilai in urut :
        if t_produksi == 0 :
            persen_jenis = 0
        else : 
            persen_jenis = (nilai / t_produksi) * 100
        print(f"{jenis :<12} {nilai:>8.1f} GWh {persen_jenis:>5.1f}%")
    
    print()
    print("FAKTOR KAPASITAS")
    for p in valid : 
        fk = ((p["produksi"] * 1000) / (p["kapasitas"] * 8760)) * 100
        print(f"{p['nama']:<14} {fk:>5.1f}%")

def main():
    while True : 
        nama_file = input("Masukan nama file CSV-nya : ")
        try :
            valid, dilewati = baca_data(nama_file)
        except FileNotFoundError :
            print(f"File tidak ditemukan : {nama_file}")
            continue
        t_kapasitas, t_produksi, prod_jenis = ringkas(valid)
        cetak_laporan (valid, dilewati, t_kapasitas, t_produksi, prod_jenis)
        break

if __name__ == "__main__" : 
    main()