# menentukan dosis pekerja radiasi apakah berada di ambang batas aman
# atau tidak
# Sumber berasala dari Undang-undang yang berlaku di indonesia

"""Pekerja 20 mSv pertahun selama 5 tahun dengan 50 mSv dalam 1 tahun tertentu
Pekerja magang umur 16-18 tahun itu 6 mSv
masyarakat 1 mSv
"""

# satuan
satuan_dosis = "milisievert"
satuan_waktu = "per tahun"

kategori = (
    input("Apakah anda pekerja, pekerja magang, atau masyarakat ? : ").strip().lower()
)

# Dosis
dosis_maksimal_pekerja = 20
dosis_maksimal_pekerja_magang = 6
dosis_maksimal_masyarakat = 1

# input dosis
dosis = float(input("Masukan dosis berdasarkan hasil pengukuran (hanya angka) : "))

if kategori == "pekerja" and dosis >= 0:
    dosas = dosis
    persentase_dosis = float((dosis / dosis_maksimal_pekerja) * 100)
    if dosas < (0.8 * dosis_maksimal_pekerja):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA AMAN"
        )
    elif dosas >= (0.8 * dosis_maksimal_pekerja) and dosas <= (
        1 * dosis_maksimal_pekerja
    ):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MENDEKATI BATAS Dosis"
        )
    else:
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MELEBIHI BATAS"
        )
elif kategori == "pekerja magang" and dosis >= 0:
    dosas = dosis
    persentase_dosis = float((dosis / dosis_maksimal_pekerja_magang) * 100)
    if dosas < (0.8 * dosis_maksimal_pekerja_magang):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA AMAN"
        )
    elif dosas >= (0.8 * dosis_maksimal_pekerja_magang) and dosas <= (
        1 * dosis_maksimal_pekerja_magang
    ):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MENDEKATI BATAS Dosis"
        )
    else:
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MELEBIHI BATAS"
        )
elif kategori == "masyarakat" and dosis >= 0:
    dosas = dosis
    persentase_dosis = float((dosis / dosis_maksimal_masyarakat) * 100)
    if dosas < (0.8 * dosis_maksimal_masyarakat):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA AMAN"
        )
    elif dosas >= (0.8 * dosis_maksimal_masyarakat) and dosas <= (
        1 * dosis_maksimal_masyarakat
    ):
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MENDEKATI BATAS Dosis"
        )
    else:
        print(
            f"Dosis tahunan anda adalah {dosas} {satuan_dosis} dan {persentase_dosis: .3f}% dari dosis maksimal dan ANDA MELEBIHI BATAS"
        )
else:
    print("EROR, Harap masukan kategori yang benar")
    print("Dosis tidak boleh bernilai minus ")
