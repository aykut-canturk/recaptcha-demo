# 🛡️ Google reCAPTCHA v3 Demo

Bu proje, Google reCAPTCHA v3 kullanarak form koruması yapan basit bir demo uygulamasıdır. Frontend HTML, backend ise FastAPI ile geliştirilmiştir.

## 📋 Özellikler

- ✅ Google reCAPTCHA v3 entegrasyonu
- ✅ FastAPI backend ile token doğrulama
- ✅ Modern ve responsive HTML arayüzü
- ✅ Bot skoru (0.0 - 1.0 arası) gösterimi
- ✅ Türkçe arayüz ve mesajlar

## 🚀 Kurulum

### 1. Gerekli Paketleri Yükleyin

```powershell
pip install -r requirements.txt
```

### 2. Google reCAPTCHA Anahtarlarını Alın

1. [Google reCAPTCHA Admin Console](https://www.google.com/recaptcha/admin) adresine gidin
2. "+" butonuna tıklayarak yeni bir site ekleyin
3. Gerekli bilgileri doldurun:
   - **Label**: Projeniz için bir isim (örn: "reCAPTCHA Demo")
   - **reCAPTCHA type**: **reCAPTCHA v3** seçin
   - **Domains**: `localhost` ekleyin (test için)
4. "Submit" butonuna tıklayın
5. Size verilen **Site Key** ve **Secret Key** anahtarlarını kaydedin

### 3. Ortam Değişkenlerini Ayarlayın

1. `.env.example` dosyasını kopyalayıp `.env` olarak kaydedin:

```powershell
Copy-Item .env.example .env
```

2. `.env` dosyasını açın ve Google'dan aldığınız anahtarları girin:

```
# Site Key (public key - frontend'de kullanılır)
RECAPTCHA_SITE_KEY=6LxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxE

# Secret Key (private key - backend'de kullanılır)
RECAPTCHA_SECRET_KEY=6LxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxE
```

**Not:** Artık site key'i de .env dosyasından okunuyor, HTML dosyasını manuel olarak düzenlemenize gerek yok!

## ▶️ Çalıştırma

Uygulamayı başlatmak için:

```powershell
python main.py
```

veya

```powershell
uvicorn main:app --reload
```

Tarayıcınızda şu adrese gidin: **http://localhost:8000**

## 📖 Kullanım

1. Formu doldurun (Ad Soyad ve E-posta)
2. "Gönder" butonuna tıklayın
3. reCAPTCHA v3 otomatik olarak çalışacak ve bir token oluşturacak
4. Backend token'ı doğrulayacak ve size bir güven skoru gösterecek
5. Skor 0.5'in üzerindeyse işlem başarılı kabul edilir

## 🔍 reCAPTCHA v3 Skorları

reCAPTCHA v3, kullanıcı etkileşimini 0.0 - 1.0 arasında bir skorla değerlendirir:

- **0.9 - 1.0**: Çok güvenilir, kesinlikle insan
- **0.7 - 0.9**: Güvenilir, büyük ihtimalle insan
- **0.5 - 0.7**: Şüpheli, ek doğrulama gerekebilir
- **0.0 - 0.5**: Bot olabilir, engellenmeli

Bu demoda, **0.5 ve üzeri** skorlar başarılı kabul edilir.

## 📁 Proje Yapısı

```
recaptcha-demo/
│
├── main.py              # FastAPI backend
├── index.html           # Frontend HTML sayfası
├── requirements.txt     # Python bağımlılıkları
├── .env.example        # Örnek ortam değişkenleri
├── .env                # Gerçek ortam değişkenleri (git'e eklenmez)
├── .gitignore          # Git ignore dosyası
└── README.md           # Bu dosya
```

## 🔧 API Endpoints

### `GET /`
Ana HTML sayfasını döndürür.

### `POST /verify-recaptcha`
reCAPTCHA token'ını doğrular.

**İstek Body:**
```json
{
  "token": "03AGdBq...",
  "name": "Ahmet Yılmaz",
  "email": "ahmet@example.com"
}
```

**Başarılı Yanıt:**
```json
{
  "success": true,
  "message": "✅ Doğrulama başarılı! Hoş geldiniz Ahmet Yılmaz",
  "score": 0.9,
  "action": "submit",
  "challenge_ts": "2025-10-08T12:00:00Z"
}
```

### `GET /health`
Uygulama sağlık durumunu kontrol eder.

## 🛠️ Teknolojiler

- **Backend**: FastAPI, Python 3.7+
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **reCAPTCHA**: Google reCAPTCHA v3
- **HTTP Client**: httpx

## 📝 Notlar

- reCAPTCHA v3 arka planda çalışır ve kullanıcıya görünmez (v2'deki gibi "robot değilim" kutusu yok)
- Her sayfa yüklendiğinde Google, kullanıcının davranışlarını analiz eder
- Token'lar tek kullanımlıktır ve kısa sürelidir (2 dakika)
- Üretim ortamında mutlaka domain'inizi reCAPTCHA admin paneline ekleyin

## 🔒 Güvenlik

- `.env` dosyasını asla GitHub'a yüklemeyin
- Secret Key'i frontend kodunda kullanmayın (sadece backend'de)
- Site Key'i frontend'de kullanabilirsiniz (public key)
- Üretimde HTTPS kullanın

## 🐛 Sorun Giderme

**"RECAPTCHA_SECRET_KEY bulunamadı" hatası:**
- `.env` dosyasının var olduğundan ve içinde `RECAPTCHA_SECRET_KEY` değişkeninin doğru tanımlandığından emin olun

**"RECAPTCHA_SITE_KEY bulunamadı" hatası:**
- `.env` dosyasının var olduğundan ve içinde `RECAPTCHA_SITE_KEY` değişkeninin doğru tanımlandığından emin olun

**"Invalid site key" hatası:**
- `.env` dosyasındaki `RECAPTCHA_SITE_KEY` değerinin doğru olduğundan emin olun

**Token doğrulama başarısız:**
- Secret Key'in doğru olduğundan emin olun
- Domain'in reCAPTCHA admin panelinde kayıtlı olduğundan emin olun (localhost için `localhost` eklenmeli)

## 📄 Lisans

Bu proje eğitim amaçlı hazırlanmış bir demo uygulamasıdır. Özgürce kullanabilirsiniz.

## 🤝 Katkıda Bulunma

Pull request'ler kabul edilir. Büyük değişiklikler için lütfen önce bir issue açarak neyi değiştirmek istediğinizi belirtin.

---

**Geliştirici:** reCAPTCHA v3 Demo  
**Tarih:** Ekim 2025  
**Version:** 1.0.0
