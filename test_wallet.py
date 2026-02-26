import pytest
from wallet import Wallet


# =========================
# TOPUP TEST
# =========================

def test_topup_negative():
    w = Wallet("Bella", saldo=0)
    assert w.topup(-1000) is False


def test_topup_fee_2_percent():
    w = Wallet("Bella", saldo=0)
    w.topup(50000)
    assert w.saldo == 50000 - (50000 * 0.02)


def test_topup_fee_1_5_percent():
    w = Wallet("Bella", saldo=0)
    w.topup(300000)
    assert w.saldo == 300000 - (300000 * 0.015)


def test_topup_fee_1_percent():
    w = Wallet("Bella", saldo=0)
    w.topup(600000)
    assert w.saldo == 600000 - (600000 * 0.01)


def test_topup_with_bonus():
    w = Wallet("Bella", saldo=0)
    w.topup(2000000)
    expected = 2000000 - (2000000 * 0.01) + 10000
    assert w.saldo == expected


def test_topup_exceed_limit():
    w = Wallet("Bella", saldo=9900000)
    assert w.topup(200000) is False


# =========================
# TRANSFER TEST
# =========================

def test_transfer_negative():
    w1 = Wallet("A", saldo=100000)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, -1000) is False


def test_transfer_non_premium_within_limit():
    w1 = Wallet("A", saldo=2000000)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, 1000000) is True


def test_transfer_non_premium_exceed_limit():
    w1 = Wallet("A", saldo=5000000)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, 3000000) is False


def test_transfer_premium_within_limit():
    w1 = Wallet("A", saldo=15000000, premium=True)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, 5000000) is True


def test_transfer_minimum_balance():
    w1 = Wallet("A", saldo=15000)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, 10000) is False


def test_transfer_fraud_detected():
    w1 = Wallet("A", saldo=10000000, umur_akun=3)
    w2 = Wallet("B", saldo=0)
    w1.transaksi_harian = 4
    assert w1.transfer(w2, 6000000) is False


def test_transfer_success_normal():
    w1 = Wallet("A", saldo=5000000)
    w2 = Wallet("B", saldo=0)
    assert w1.transfer(w2, 1000000) is True


# =========================
# TARIK TEST
# =========================

def test_tarik_negative():
    w = Wallet("Bella", saldo=100000)
    assert w.tarik(-5000) is False


def test_tarik_exceed_balance():
    w = Wallet("Bella", saldo=50000)
    assert w.tarik(100000) is False


def test_tarik_success():
    w = Wallet("Bella", saldo=100000)
    assert w.tarik(50000) is True
    assert w.saldo == 50000


# =========================
# DETECT FRAUD TEST
# =========================

def test_detect_fraud_true():
    w = Wallet("Bella", saldo=10000000, umur_akun=2)
    w.transaksi_harian = 4
    assert w.detect_fraud(6000000) is True


def test_detect_fraud_false():
    w = Wallet("Bella", saldo=10000000, umur_akun=10)
    w.transaksi_harian = 1
    assert w.detect_fraud(6000000) is False


# =========================
# STATUS TEST
# =========================

def test_status_kosong():
    w = Wallet("Bella", saldo=0)
    assert w.status() == "KOSONG"


def test_status_minimum():
    w = Wallet("Bella", saldo=50000)
    assert w.status() == "MINIMUM"


def test_status_normal():
    w = Wallet("Bella", saldo=500000)
    assert w.status() == "NORMAL"


def test_status_sultan():
    w = Wallet("Bella", saldo=2000000)
    assert w.status() == "SULTAN"


# =========================
# HITUNG FEE & BONUS TEST
# =========================

def test_hitung_fee_2_percent():
    w = Wallet("Bella")
    assert w.hitung_fee(50000) == 50000 * 0.02


def test_hitung_bonus_active():
    w = Wallet("Bella")
    assert w.hitung_bonus(2000000) == 10000