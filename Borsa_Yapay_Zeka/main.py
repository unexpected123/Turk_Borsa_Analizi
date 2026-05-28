from haber_botu import haber_ve_tweet_topla
from analiz_motoru import yapay_zeka_duygu_analizi
import time

bist_hisseleri = ["THYAO", "ASELS", "SISE", "MIATK", "ALFAS"]

print("==== LOKAL YAPAY ZEKA (OLLAMA) BORSA BOTU BAŞLIYOR ====")

for hisse in bist_hisseleri:
    print(f"\n--- HEDEF: {hisse} ---")
    
    # 1. Aşama: Veri toplama
    haberler = haber_ve_tweet_topla(hisse)
    
    # 2. Aşama: Ollama'ya yorumlatma
    if len(haberler) > 0:
        print(f"[OLLAMA] Veriler işleniyor, lütfen bekleyin...")
        sonuc = yapay_zeka_duygu_analizi(hisse, haberler)
        print("\n==== SONUÇ ====")
        print(sonuc)
        print("===============")
    else:
        print(f"[{hisse}] için internetten yeterli veri bulunamadı.")
        
    # Siteler (Selenium) bizi bot olarak algılamasın diye 15 saniye mola
    time.sleep(15)