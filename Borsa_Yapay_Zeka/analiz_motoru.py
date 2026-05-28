import requests
import json

def yapay_zeka_duygu_analizi(hisse_kodu, toplanan_haberler):
    # Haberleri tek bir metin haline getiriyoruz
    birlestirilmis = "\n".join([f"[{h['kaynak']}]: {h['metin']}" for h in toplanan_haberler])
    
    prompt = f"""
    Sen BIST 100 analiz uzmanısın. 
    Aşağıda {hisse_kodu} hissesi hakkında 6 farklı kaynaktan (X dahil) toplanmış veriler var.
    Lütfen bu verileri sentezle. Eğer Twitter'daki yatırımcı coşkusu ile kurumsal veriler çelişiyorsa bunu belirt.
    
    Veriler:
    {birlestirilmis}
    
    Kesinlikle şu formatta yanıt ver:
    Skor: [-10 ile +10 arası sayı]
    Ozet: [Tüm kaynakların genel sentezinden oluşan tek cümlelik net analiz]
    """
    
    url = "http://localhost:11434/api/generate"
    
    payload = {
        # DİKKAT: Buraya Ollama'ya kurduğun modelin tam adını yazmalısın. 
        # Genellikle "deepseek-r1" veya "deepseek-coder" olur.
        "model": "deepseek-r1", 
        "prompt": prompt,
        "stream": False 
    }
    
    try:
        response = requests.post(url, json=payload)
        yanit = response.json()
        return yanit['response']
    except Exception as e:
        return f"Skor: 0\nOzet: Ollama'ya bağlanılamadı. Arka planda açık olduğundan emin ol. Hata: {e}"