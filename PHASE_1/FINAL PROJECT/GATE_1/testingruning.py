def format_waktu(detik) : 
    jam = detik // 3600
    sisa = detik % 3600
    menit = sisa // 60
    detik_akhir = sisa % 60  
    return (f"{jam:02d}:{menit:02d}:{detik_akhir:02d}")


print(format_waktu(59))