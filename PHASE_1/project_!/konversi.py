eV_Joule = 1.602176634e-19

Energi_MeV = float(input("masukan energi dalam MeV :"))
MeV_to_eV = 1000000
energi_eV = MeV_to_eV * Energi_MeV
energi_Joule = energi_eV * eV_Joule
print(f"HASIL KONVERSI MeV ke eV adlaah = {energi_eV:.3e} eV.")
print(f"HASIL KONVERSI eV ke joule ADALAH = {energi_Joule:.3e} Joule.")


# Versi menggunakan fungsi
def MevtoeV(MeV):
    eV = MeV * 1000000
    return eV


MevtoeV(2.5)


def eVtoJoule(eV):
    Joule = eV * 1.602176634e-19
    print(Joule)


eVtoJoule(MevtoeV(2.5))
