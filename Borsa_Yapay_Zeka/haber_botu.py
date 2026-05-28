from selenium import webdriver
from bs4 import BeautifulSoup
import time

def haber_ve_tweet_topla(hisse_kodu):
    print(f"\n[BOT] {hisse_kodu} için 6 kaynaklı (X dahil) derin tarama başlıyor...")
    options = webdriver.ChromeOptions()
    options.add_argument("--headless") # Arka planda gizli çalışır
    options.add_argument("--log-level=3") # Gereksiz uyarıları kapatır
    driver = webdriver.Chrome(options=options)
    
    kaynaklar = [
        {"isim": "TradingView", "url": f"https://tr.tradingview.com/symbols/BIST-{hisse_kodu}/news/"},
        {"isim": "IsYatirim", "url": f"https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/default.aspx?hisse={hisse_kodu}"},
        {"isim": "HisseNet", "url": f"https://www.hisse.net/topluluk/tags.php?tag={hisse_kodu.lower()}"},
        {"isim": "Midas", "url": f"https://www.getmidas.com/kulaklik/?s={hisse_kodu}"},
        {"isim": "Bloomberg", "url": f"https://www.bloomberght.com/ara?q={hisse_kodu}"},
        {"isim": "Twitter_X", "url": f"https://twitter.com/search?q={hisse_kodu}&f=live"}
    ]
    
    toplanan_metinler = []
    
    for k in kaynaklar:
        try:
            driver.get(k["url"])
            time.sleep(5) # Sitelerin tam yüklenmesi için 5 saniye
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            
            # Twitter için özel yapılandırma, diğerleri için genel yapılandırma
            if k["isim"] == "Twitter_X":
                tweetler = soup.find_all('div', {'data-testid': 'tweetText'})
                for t in tweetler[:3]:
                    toplanan_metinler.append({"kaynak": "Twitter_X", "metin": t.text.strip()})
            else:
                for blok in soup.find_all(['h3', 'p', 'div'])[:4]:
                    metin = blok.text.strip()
                    if len(metin) > 40: # Kısa çöp metinleri atla
                        toplanan_metinler.append({"kaynak": k["isim"], "metin": metin})
                        
            print(f"-> {k['isim']} başarıyla tarandı.")
        except Exception:
            print(f"-> {k['isim']} sitesinden veri çekilemedi (Güvenlik duvarı veya boş sayfa).")
            
    driver.quit()
    return toplanan_metinler