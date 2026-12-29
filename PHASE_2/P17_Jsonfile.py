import json


def simpan_buku(buku, path) : 
        with open(path, "w", encoding="utf-8") as f : 
              json.dump(buku, f, indent=2, ensure_ascii=False, sort_keys=True )


isotop_dict = {
        "C-14": (5700, "tahun"),
        "Co-60": (5.27, "tahun"),
        "I-131": (8.0252, "hari"),
        "Cs-137": (30, "tahun"),
}

def muat_buku(path) : 
        try : 
                with open(path, "r", encoding = "utf-8") as f : 
                        data = json.load(f)
                baru = {}
                for nama, nilai in data.items() :
                        baru[nama] = tuple(nilai)
                return baru
        except(FileNotFoundError) :
                print(f"File [{path}] belum ada!")
                return isotop_dict.copy()
        except (json.JSONDecodeError,TypeError, AttributeError) :
                print(f"File [{path}] Rusak atau formatnya salah!")
                return isotop_dict.copy()


def tambah_isotop(buku, nama, waktu_paruh, satuan):
        if nama in buku : 
                test = input("Isotop sudah terdaftar ! Apakah anda ingin memperbarui ? (ya/tidak) = ").strip().lower()
                if test == "ya" : 
                        buku[nama] = (waktu_paruh, satuan)
                        print("Library sudah diperbarui!")
                else : 
                        print("DIBATALKAN!")
        else : 
                test2 = input("Nama Isotop yang dimasukan belum terdaftar ! apakah anda ingin menambahkan ? (ya/tidak) = ").lower().strip()
                if test2 == "ya" :
                        buku[nama] = (waktu_paruh, satuan)
                else : 
                        print("DIBATALKAN!")


def main():
        buku = muat_buku("buku_isotop.json")
        tambah_isotop(buku, "Sr-90", 28.8, "tahun")
        simpan_buku(buku,"buku_isotop.json")
        buku2 = muat_buku("buku_isotop.json")
        print(buku2==buku)
        print("Sr-90 ada :", "Sr-90" in buku2)


if __name__ == "__main__" :
        main()



