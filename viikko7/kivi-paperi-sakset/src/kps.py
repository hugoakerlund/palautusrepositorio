from tuomari import Tuomari

VOITTOON_TARVITTAVAT_PISTEET = 5

class KiviPaperiSakset:
    def pelaa(self):

        print("Peli loppuu, kun pelaaja antaa virheellisen siirron tai jompikumpi saa 5 voittoa")
        tuomari = Tuomari()
        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)
            if (tuomari.ekan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET
                    or tuomari.tokan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET):
                break
            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"
