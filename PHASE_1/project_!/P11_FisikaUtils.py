# membuat beberapa fungsi terkait dengan bidang fisika
import math


# 1. Fungsi konversi satuan
def mev_ke_joule(energi_MeV):
    energi_Joule = (energi_MeV * 10**6) * 1.602176634e-19
    return energi_Joule


# KASUS UJI #1
#print(f"{mev_ke_joule(2.5):.4e}")
#print(math.isclose(4.0054e-13, 4.0064e-13))
#assert(mev_ke_joule(2.5) - 4.0054e-13) < 8.0054e-13

# Fungsi konstanta peluruhan
def konstanta_peluruhan(waktu_paruh):
    return math.log(2) / waktu_paruh


# KASUS UJI #2
print(konstanta_peluruhan(30))
assert(konstanta_peluruhan(30)) < 0.032974715961549395

# Aktivitas tersisa
def aktivitas_tersisa(a0, waktu_paruh, t):
    return  a0 * math.exp(-1 * konstanta_peluruhan(waktu_paruh) * t)


# KASUS UJI #3
print(f"{aktivitas_tersisa(1000, 30.17, 30.17):.3e}")
print(f"{aktivitas_tersisa(1000, 30.17, 10):.3e}")
print(f"{aktivitas_tersisa(1000, 0.023104906018664842, 30):.3e}")


print(1000 * math.exp(-1 * konstanta_peluruhan(30) * 30))

# Waktu_mencapai fraksi
def waktu_mencapai_fraksi(waktu_paruh, fraksi):
    return math.log(fraksi) / (-1 * konstanta_peluruhan(waktu_paruh))


# KASUS UJI #4
#print(waktu_mencapai_fraksi(30.17, 0.5))
#print(waktu_mencapai_fraksi(30.17, 0.25))


# waktu paruh dari lambda
def waktu_paruh_dari_lambda(lam):
    return math.log(2) / lam


# KASUS UJI #5
#print(waktu_paruh_dari_lambda(konstanta_peluruhan(30.17)))
