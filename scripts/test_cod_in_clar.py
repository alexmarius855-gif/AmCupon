"""
Test: garda „cod in clar in articol" din verifica_site.py (14.12.2026).

Ruleaza:  python scripts/test_cod_in_clar.py      (iese cu 1 la prima asteptare incalcata)

De ce exista: 06-14.12.2026 publicarea a stat o saptamana pe garda asta. Codurile active „CHRISTMAS"
(PufRelax) si „Winter" (NH Hotels, Oyrosy, Mooyius) sunt si cuvinte din numele campaniilor
(„CHRISTMAS DEALS la PufRelax!", „Winter Offer is Live!", „Fall & Winter Campaign Package"), iar garda
le gasea oriunde in text. Niciun articol nu scria codul ca pe un cod. Regula: un cod cu cifre conteaza
oriunde; un cod facut doar din litere conteaza doar cand e scris ca un cod — dupa cod/codul/code/
coupon/voucher/promo, intre `...`, sau urmat de „ -- " ca in listele de trepte („BF12 -- Extra 12%").
Pica pe regula din 07.10 (cazurile cu numele campaniilor) si pe o regula care n-ar mai prinde codul
scris ca un cod (cazurile „Use code: CHRISTMAS", „cu codul Winter").
"""
import os
import sys

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AICI)
from verifica_site import articole_cu_cod_in_clar  # noqa: E402

MAGAZINE = [
    {"magazin": "pufrelax.com", "promotii": [{"cod_cupon": "CHRISTMAS"}]},
    {"magazin": "nh-hotels.com", "promotii": [{"cod_cupon": "Winter"}]},
    {"magazin": "cvlife.com", "promotii": [{"cod_cupon": "30CVLIFE"}]},
    {"magazin": "x.ro", "promotii": [{"cod_cupon": "FALL"}]},  # prea scurt si fara cifre: ignorat
]

esecuri = 0


def verifica(nume, text, asteptat):
    global esecuri
    gasit = bool(articole_cu_cod_in_clar([{"slug": "a", "content": text}], MAGAZINE))
    if gasit != asteptat:
        esecuri += 1
        print(f"  PICA  {nume}: asteptat {'prins' if asteptat else 'lasat'}, a fost {'prins' if gasit else 'lasat'}")
    else:
        print(f"  ok    {nume}")


print("Trebuie PRINSE (codul scris intreg, ca un cod):")
verifica("cod cu cifre, dupa Use Code", "Reducere 30%. Use Code: 30CVLIFE la checkout.", True)
verifica("cod cu cifre, oriunde", "Oferta 30CVLIFE e valabila azi.", True)
verifica("cod din litere dupa Use code", "Use code: CHRISTMAS at checkout", True)
verifica("cod din litere dupa codul", "Plateste mai putin cu codul Winter la rezervare.", True)
verifica("cod din litere dupa cod + bold", "Cod: **Winter**", True)
verifica("cod din litere intre backticks", "Cod: `CHRISTMAS`", True)
verifica("cod din litere in lista de trepte", "CHRISTMAS -- Extra 10% OFF", True)
verifica("cod din litere dupa coupon", "Coupon CHRISTMAS for 15% off", True)

print("Trebuie LASATE (numele campaniei, cod mascat, cuvant scurt):")
verifica("titlu PufRelax", "**1. Christmas Deals PufRelax**\n   _CHRISTMAS DEALS la PufRelax! Intre 3 si 22 decembrie..._", False)
verifica("titlu NH Hotels", "**1. Winter Offer is Live! Up to 20% off | Minor Hotels**\n   Cod: `******RS`", False)
verifica("titlu Oyrosy", "**1. Fall & Winter Campaign Package**\n   _Buy$189, get $15 off_", False)
verifica("titlu Bestseller", "**1. Winter Sale (4–9 decembrie) la Bestseller.ro**", False)
verifica("cod mascat", "Cod: `***LE`  [Vezi oferta →](/cod-reducere/uniquestore.ro)", False)
verifica("cuvant scurt FALL", "Use code: FALL", False)
verifica("alt cuvant dupa cod", "Vezi codul complet si toate promotiile. Winter is coming.", False)

if esecuri:
    print(f"\n{esecuri} asteptari incalcate")
    sys.exit(1)
print("\nOK")
