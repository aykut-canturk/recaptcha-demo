# 🛡️ Google reCAPTCHA v2 Demo

Bu proje, Google reCAPTCHA v2 kullanarak form koruması yapan basit bir demo uygulamasıdır. Frontend HTML, backend ise FastAPI ile geliştirilmiştir.

## 📋 Özellikler

- ✅ Google reCAPTCHA v2 entegrasyonu (Checkbox)
- ✅ FastAPI backend ile token doğrulama
- ✅ Modern ve responsive HTML arayüzü
- ✅ Görünür "Robot değilim" kutusu
- ✅ Türkçe arayüz ve mesajlar
- ✅ .env dosyasından otomatik anahtar yönetimi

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
   - **reCAPTCHA type**: **reCAPTCHA v2** seçin ve **"I'm not a robot" Checkbox** seçeneğini işaretleyin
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
2. **"Robot değilim"** kutusunu işaretleyin
3. "Gönder" butonuna tıklayın
4. Backend reCAPTCHA token'ını doğrulayacak
5. Başarılı ise onay mesajı göreceksiniz

## 🔍 reCAPTCHA v2 vs v3

**reCAPTCHA v2 (Bu proje):**
- ✅ Kullanıcıya görünür "Robot değilim" kutusu
- ✅ Basit ve anlaşılır
- ✅ Kesin sonuç: Başarılı veya Başarısız
- ❌ Kullanıcı etkileşimi gerektirir

**reCAPTCHA v3 (Alternatif):**
- ✅ Görünmez, arka planda çalışır
- ✅ Kullanıcı deneyimini bozmaz
- ✅ 0.0-1.0 arası risk skoru verir
- ❌ Daha karmaşık değerlendirme gerektirir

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
  "challenge_ts": "2025-10-08T12:00:00Z",
  "hostname": "localhost"
}
```

**Başarısız Yanıt:**
```json
{
  "success": false,
  "message": "❌ reCAPTCHA doğrulaması başarısız",
  "errors": ["invalid-input-response"]
}
```

### `GET /health`
Uygulama sağlık durumunu kontrol eder.

## 🛠️ Teknolojiler

- **Backend**: FastAPI, Python 3.7+
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **reCAPTCHA**: Google reCAPTCHA v2 (Checkbox)
- **HTTP Client**: httpx

## 📝 Notlar

- reCAPTCHA v2, kullanıcıya görünür bir "Robot değilim" kutusu gösterir
- Kullanıcının kutuyu işaretlemesi gerekir
- Token'lar tek kullanımlıktır ve kısa sürelidir (2 dakika)
- Üretim ortamında mutlaka domain'inizi reCAPTCHA admin paneline ekleyin
- reCAPTCHA v2, v3'e göre daha fazla kullanıcı etkileşimi gerektirir ama daha kesin sonuç verir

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

**Geliştirici:** reCAPTCHA v2 Demo  
**Tarih:** Ekim 2025  
**Version:** 2.0.0
