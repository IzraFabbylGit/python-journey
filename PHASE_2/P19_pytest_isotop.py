import pytest
from P18_class_isotop import Isotop


def test_data_tersimpan():
    test = Isotop("Cs-137", 30, "tahun")
    assert test.nama == "Cs-137"
    assert test.waktu_paruh == 30
    assert test.satuan == "tahun"


def test_lam_cs137():
    test = Isotop("Cs-137", 30, "tahun")
    assert test.lam() == pytest.approx(0.0231049)


def test_aktivitas_satu_waktu_paruh():
    test = Isotop("Cs-137", 30, "tahun")
    assert test.aktivitas(100, 30) == pytest.approx(50)
    assert test.aktivitas(100, 0) == pytest.approx(100)
    assert test.aktivitas(100, 10) == pytest.approx(79.3701)

def test_aktivitas_I131_sepuluh_tahun ():
    iso = Isotop("I-131", 8.0252, "hari")
    assert iso.aktivitas(100, 8.0252) == pytest.approx(50)
    assert iso.waktu_untuk_fraksi(0.25) == pytest.approx(16.0504)
    assert iso.waktu_untuk_fraksi(0.5) == pytest.approx(8.0252)


def test_waktu_paruh_nol_ditolak(): 
    with pytest.raises(ValueError):
        Isotop("Cs-137", 0, "tahun")

def test_aktivitas_t_nol():
    test = Isotop("Cs-137", 30, "tahun")    
    assert test.aktivitas(100, 0) == pytest.approx(100)
    
def test_aktivitas_t_negatif_ditolak ():
    test = Isotop("Cs-137", 30, "tahun")         
    with pytest.raises(ValueError) : 
        test.aktivitas(100, -1)
    
def test_waktu_fraksi_2_ditolak () :
    test = Isotop("Cs-137", 30, "tahun")        
    with pytest.raises(ValueError) :
        test.waktu_untuk_fraksi(2)

def test_str_nama ():
    test = Isotop("Cs-137", 30, "tahun")        
    assert str(test) == "Cs-137 (waktu paruh 30 tahun)"

def test_waktu_paruh_negatif ():
    with pytest.raises(ValueError) : 
        Isotop("Cs-137", -1, "tahun")
        

def test_lam_I131():
    test = Isotop("I-131", 8.0252, "hari")
    assert test.lam() == pytest.approx(0.0863713) 
