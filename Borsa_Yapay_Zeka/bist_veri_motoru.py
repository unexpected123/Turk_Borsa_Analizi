import yfinance as yf
import pandas as pd
import pandas_ta as ta
import warnings
warnings.filterwarnings('ignore')

def piyasayi_tara():
    # BIST 100 ve Momentum Hisseleri (UCAYM, TARKM vb. eklendi, hatalı olanlar çıkarıldı)
    bist_hisseleri = [
        "AKBNK", "AKSA", "AKSEN", "ALARK", "ALBRK", "ALFAS", "ARCLK", "ASELS", "ASTOR", "BERA",
        "BIMAS", "BIOEN", "BRSAN", "BRYAT", "CCOLA", "CIMSA", "CWENE", "DOAS", "DOHOL", "ECILC", 
        "EGEEN", "EKGYO", "ENJSA", "ENKAI", "EREGL", "EUPWR", "FROTO", "GARAN", "GESAN", "GUBRF", 
        "GWIND", "HALKB", "HEKTS", "ISCTR", "ISGYO", "ISMEN", "IZMDC", "KCAER", 
        "KCHOL", "KONTR", "KORDS", "MAVI", "MGROS", "MIATK", "ODAS", "OTKAR", 
        "OYAKC", "PETKM", "PGSUS", "QUAGR", "SAHOL", "SASA", "SAYAS", "SDTTR", "SISE", "SKBNK", 
        "SMRTG", "SOKM", "TABGD", "TCELL", "THYAO", "TKFEN", "TOASO", "TSKB", "TTKOM", "TTRAK", 
        "TUPRS", "TURSG", "ULKER", "VAKBN", "VESTL", "YEOTK", "YKBNK",
        "UCAYM", "TARKM", "REEDR", "PATEK", "ALVES", "FONET", "ONCSM", "KLSER", "EBEBK"
    ]

    semboller = [f"{hisse}.IS" for hisse in bist_hisseleri]

    print(f"\n[SİSTEM] {len(bist_hisseleri)} hisse için canlı veriler topluca indiriliyor...")

    # Verileri çekiyoruz
    veri = yf.download(semboller, period="1mo", interval="1d", group_by='ticker', progress=False)

    yukselecekler = []
    dusecekler = []

    # Hisseleri tek tek analiz döngüsüne sokuyoruz
    for hisse in bist_hisseleri:
        sembol = f"{hisse}.IS"
        try:
            hisse_veri = veri[sembol].dropna()
            if hisse_veri.empty:
                continue
                
            # Teknik hesaplamalar
            hisse_veri.ta.rsi(length=14, append=True)
            hisse_veri.ta.sma(length=10, append=True)
            
            guncel_satir = hisse_veri.iloc[-1]
            anlik_fiyat = float(guncel_satir['Close'])
            rsi = float(guncel_satir['RSI_14'])
            sma_10 = float(guncel_satir['SMA_10'])
            
            # Algoritma Koşulları
            if anlik_fiyat > sma_10 and 55 < rsi < 70:
                hedef_fiyat = anlik_fiyat * 1.05
                yukselecekler.append({
                    "Hisse": hisse, "Fiyat": anlik_fiyat, "RSI": rsi, "Hedef (+%5)": hedef_fiyat
                })
            elif anlik_fiyat < sma_10 and rsi < 40:
                zarar_noktasi = anlik_fiyat * 0.95
                dusecekler.append({
                    "Hisse": hisse, "Fiyat": anlik_fiyat, "RSI": rsi, "Risk (-%5)": zarar_noktasi
                })
        except Exception:
            continue # Hataya düşen hisseyi atla, sistemi durdurma

    # Terminal raporu
    print("\n" + "=" * 60)
    print(f" 🔥 %5+ YÜKSELİŞ ÖNGÖRÜLEN HİSSELER ({len(yukselecekler)} adet) 🔥")
    print("=" * 60)
    if yukselecekler:
        print(pd.DataFrame(yukselecekler).to_string(index=False))
    else:
        print("Şu an yükseliş formasyonunda olan hisse bulunamadı.")

    # Bulunan listeleri main.py'ye gönder (Return)
    return yukselecekler, dusecekler

# Eğer sadece bu dosyayı test etmek istersen çalışır
if __name__ == "__main__":
    piyasayi_tara()