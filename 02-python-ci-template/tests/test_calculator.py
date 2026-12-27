import pytest

from src.calculator import bagi, kali, kurang, tambah


def test_tambah():
    assert tambah(2, 3) == 6


def test_kurang():
    assert kurang(5, 3) == 2


def test_kali():
    assert kali(4, 3) == 12


def test_bagi():
    assert bagi(10, 4) == 2.5


def test_bagi_nol_ditolak():
    with pytest.raises(ValueError):
        bagi(10, 0)
