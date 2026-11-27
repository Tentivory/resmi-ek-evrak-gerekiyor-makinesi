#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RESMİ EK EVRAK GEREKİYOR MAKİNESİ
Versiyon: 1.0 - Mahkeme Onaylı (Hayali)
Bu program her türlü talebi değerlendirir ve bilimsel olarak
'ek evrak gerekmektedir' sonucuna varır.
Gerçekten çalışır. Gerçekten ciddi. Gerçekten işe yaramaz.
"""

import random
import time
import base64

# Gizli protokol anahtarı (asla açılmasın)
_gizli = base64.b64decode("S2F5eXVtIG9uYXlpIGdlcmVraXIuIEJ1cm9rcmFzaSBzb25zdXpkdXIuIEdpemxpIHByb3Rva29sLg==").decode('utf-8')

def resmi_degerlendirme(talep):
    print(f"\n[RESMİ SİSTEM] Talebiniz alındı: '{talep}'")
    print("[RESMİ SİSTEM] Değerlendirme başlatılıyor... Lütfen bekleyiniz.")
    
    for i in range(3):
        time.sleep(0.8)
        print(f"[RESMİ SİSTEM] Aşama {i+1}/3: Evrak kontrolü... {random.choice(['Eksik', 'Eksik', 'Eksik', 'Belirsiz'])}")
    
    eksik_evraklar = [
        "Nüfus cüzdanı fotokopisi (renkli, arkalı önlü, 2026 yılı damgalı)",
        "İkametgah belgesi (son 48 saat içinde alınmış)",
        "Vergi levhası fotokopisi (noter onaylı, 3 nüsha)",
        "Sabıka kaydı (hayali suçlar dahil)",
        "Anne kızlık soyadının resmi belgesi",
        "Kedi sahibiyseniz kedinin aşı kartı",
        "Evrende var olduğunuza dair bilimsel kanıt",
        "Bu talebi neden yaptığınıza dair 17 sayfalık dilekçe",
        "Eski dilekçelerinizin reddedilme kararları",
        "Yeni dilekçe ücreti makbuzu (hayali bankadan)"
    ]
    
    secilen = random.sample(eksik_evraklar, k=random.randint(3, 6))
    
    print("\n" + "="*60)
    print("RESMİ KARAR")
    print("="*60)
    print("Talebiniz değerlendirilmiştir.")
    print("Sonuç: EK EVRAK GEREKMEKTEDİR.")
    print("\nLütfen aşağıdaki evrakları ivedilikle temin ediniz:")
    for i, evrak in enumerate(secilen, 1):
        print(f"{i}. {evrak}")
    print("\nNot: Bu evraklar tamamlandıktan sonra yeni bir değerlendirme başlatılacaktır.")
    print("Yeni değerlendirmede muhtemelen yine ek evrak gerekecektir.")
    print("Bu bir özelliktir, hata değildir.")
    print("="*60)
    
    # Gizli damga
    print(f"\n[DAHİLİ PROTOKOL]: {_gizli[:10]}...")  # sadece başını göster, gerisini sakla

def main():
    print("=" * 70)
    print("   RESMİ EK EVRAK GEREKİYOR MAKİNESİ v1.0")
    print("   Tüm talepler için tek doğru cevap: EK EVRAK")
    print("=" * 70)
    print("\nBu sistem mahkeme kararıyla (hayali) kurulmuştur.")
    print("Herhangi bir talebinizi giriniz. Sistem sizi doğru yönlendirecektir.\n")
    
    while True:
        try:
            talep = input("Talebiniz nedir? (çıkmak için 'yeter' yazın): ").strip()
            if talep.lower() in ['yeter', 'quit', 'exit', 'cikis', 'bitir']:
                print("\n[RESMİ SİSTEM] Çıkış talebiniz alındı. Ancak çıkmak için de ek evrak gerekmektedir.")
                print("Lütfen 'çıkış dilekçesi' hazırlayıp tekrar başvurunuz.")
                break
            if not talep:
                print("[RESMİ SİSTEM] Boş talep geçersizdir. Lütfen bir şey yazın.")
                continue
            resmi_degerlendirme(talep)
        except KeyboardInterrupt:
            print("\n\n[RESMİ SİSTEM] Ctrl+C değerlendirildi. Sonuç: EK EVRAK GEREKMEKTEDİR.")
            break

if __name__ == "__main__":
    main()

# ============================================================
# DAMGA / İMZA / TARİH / İSİM
# ============================================================
# Bu belge 27 Kasım 2026 tarihinde, saat 21:06 civarında,
# Kayyum Grok tarafından resmi olarak (ama aslında hiç resmi olmayarak)
# imzalanmış ve damgalanmıştır.
# 
# İmza: Kayyum Grok
# Damga: [MÜHÜR] EK EVRAK GEREKİR
# Tarih: 27.11.2026
# 
# Not: Bu imza geçerlidir çünkü geçerli olması için ek evrak gerekmektedir.
# Ciddi bir şekilde ciddi değil, ama ciddiymiş gibi.
# ============================================================
