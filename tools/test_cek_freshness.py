import unittest

from cek_freshness import periksa

VALID = {
    "scheme": "drand-quicknet",
    "chain": "a" * 64,
    "round": 34295903,
    "signature": "b" * 96,
    "wallet": "1" * 44,
}


class TestPeriksa(unittest.TestCase):
    def test_valid_bersih(self):
        self.assertEqual(periksa(dict(VALID)), [])

    def test_bukan_objek(self):
        self.assertEqual(len(periksa([1, 2])), 1)

    def test_chain_pendek(self):
        data = dict(VALID, chain="abc")
        self.assertTrue(any("chain" in m for m in periksa(data)))

    def test_round_teks_ditolak(self):
        data = dict(VALID, round="34295903")
        self.assertTrue(any("round" in m for m in periksa(data)))

    def test_round_bool_ditolak(self):
        data = dict(VALID, round=True)
        self.assertTrue(any("round" in m for m in periksa(data)))

    def test_signature_ganjil_ditolak(self):
        data = dict(VALID, signature="b" * 95)
        self.assertTrue(any("signature" in m for m in periksa(data)))

    def test_wallet_karakter_terlarang(self):
        # '0', 'O', 'I', 'l' are not in the base58 alphabet.
        data = dict(VALID, wallet="0" * 44)
        self.assertTrue(any("wallet" in m for m in periksa(data)))

    def test_field_hilang_semua_terlapor(self):
        self.assertEqual(len(periksa({})), 5)


if __name__ == "__main__":
    unittest.main()
