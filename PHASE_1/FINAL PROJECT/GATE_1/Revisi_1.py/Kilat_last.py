def kelas_energi(e_mev) : 
    if e_mev >= 0 and e_mev <0.1 :
        return "rendah"
    elif e_mev >= 0.1 and e_mev <= 2.0 : 
        return  "sedang"
    elif e_mev > 2.0 :
        return "tinggi"
    else : 
        return "invalid"


def gandakan_tanpa_ubah (data) :
    return [i*2 for i in data]

def format_waktu(detik) : 
    jam = detik // 3600
    sisa = detik % jam  
    menit = sisa // 60
    detik_akhir = sisa % menit 
    return (f"{jam:__d}:{menit:__d}:{detik_akhir:__d}")