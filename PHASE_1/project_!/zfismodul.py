# membuat beberapa fungsi terkait dengan bidang fisika
import math


# 1. Fungsi konversi satuan
def mev_ke_joule(energi_MeV):
    energi_Joule = (energi_MeV * 10**6) * 1.602176634e-19
    return energi_Joule


# 2. Fungsi konstanta peluruhan
def konstanta_peluruhan(waktu_paruh):
    return math.log(2) / waktu_paruh


# 3. Aktivitas tersisa
def aktivitas_tersisa(a0, waktu_paruh, t):
    return a0 * (math.exp(-1 * (konstanta_peluruhan(waktu_paruh)) * t))


# 4. Waktu_mencapai fraksi
def waktu_mencapai_fraksi(waktu_paruh, fraksi):
    return math.log(fraksi) / (-1 * konstanta_peluruhan(waktu_paruh))


# 5. waktu paruh dari lambda
def waktu_paruh_dari_lambda(lam):
    return math.log(2) / lam
