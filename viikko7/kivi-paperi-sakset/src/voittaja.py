VOITTOON_TARVITTAVAT_PISTEET = 3
VOITTOON_TARVITTAVA_JOHTO = 2

def ensimmainen_voittaa(pisteet):
    return (pisteet.ekan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET \
            and pisteet.ekan_pisteet - pisteet.tokan_pisteet >= VOITTOON_TARVITTAVA_JOHTO)

def toinen_voittaa(pisteet):
    return (pisteet.tokan_pisteet >= VOITTOON_TARVITTAVAT_PISTEET \
            and pisteet.tokan_pisteet - pisteet.ekan_pisteet >= VOITTOON_TARVITTAVA_JOHTO)

def peli_paattyy(pisteet):
    return ensimmainen_voittaa(pisteet) or toinen_voittaa(pisteet)
