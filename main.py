from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import httpx
import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

app = FastAPI(title="reCAPTCHA v3 Demo")

# CORS ayarları
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# reCAPTCHA anahtarlarını .env dosyasından al
RECAPTCHA_SECRET_KEY = os.getenv("RECAPTCHA_SECRET_KEY")
RECAPTCHA_SITE_KEY = os.getenv("RECAPTCHA_SITE_KEY")

if not RECAPTCHA_SECRET_KEY:
    print("⚠️  UYARI: RECAPTCHA_SECRET_KEY bulunamadı! .env dosyasını kontrol edin.")

if not RECAPTCHA_SITE_KEY:
    print("⚠️  UYARI: RECAPTCHA_SITE_KEY bulunamadı! .env dosyasını kontrol edin.")


class RecaptchaRequest(BaseModel):
    token: str
    name: str
    email: str


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Ana sayfayı döndür"""
    with open("index.html", "r", encoding="utf-8") as f:
        html_content = f.read()

    # HTML içindeki placeholder'ları gerçek değerlerle değiştir
    html_content = html_content.replace(
        "{{RECAPTCHA_SITE_KEY}}", RECAPTCHA_SITE_KEY or "YOUR_SITE_KEY"
    )

    return html_content


@app.post("/verify-recaptcha")
async def verify_recaptcha(request: RecaptchaRequest):
    """
    reCAPTCHA token'ı Google API ile doğrula
    """
    if not RECAPTCHA_SECRET_KEY:
        raise HTTPException(
            status_code=500, detail="reCAPTCHA secret key yapılandırılmamış"
        )

    # Google reCAPTCHA API'sine istek gönder
    async with httpx.AsyncClient(verify=False) as client:
        try:
            response = await client.post(
                "https://www.google.com/recaptcha/api/siteverify",
                data={"secret": RECAPTCHA_SECRET_KEY, "response": request.token},
            )
            result = response.json()

            # Başarı durumunu kontrol et
            if result.get("success"):
                score = result.get("score", 0)

                # reCAPTCHA v3 score'u 0.0 - 1.0 arasındadır
                # 0.5 ve üzeri genellikle güvenilir kabul edilir
                if score >= 0.5:
                    return {
                        "success": True,
                        "message": f"✅ Doğrulama başarılı! Hoş geldiniz {request.name}",
                        "score": score,
                        "action": result.get("action"),
                        "challenge_ts": result.get("challenge_ts"),
                    }
                else:
                    return {
                        "success": False,
                        "message": "⚠️ Bot olabilirsiniz. Lütfen tekrar deneyin.",
                        "score": score,
                    }
            else:
                error_codes = result.get("error-codes", [])
                return {
                    "success": False,
                    "message": "❌ reCAPTCHA doğrulaması başarısız",
                    "errors": error_codes,
                }

        except Exception as e:
            raise HTTPException(
                status_code=500, detail=f"Doğrulama sırasında hata oluştu: {str(e)}"
            )


@app.get("/health")
async def health_check():
    """Sağlık kontrolü endpoint'i"""
    return {
        "status": "healthy",
        "recaptcha_secret_configured": RECAPTCHA_SECRET_KEY is not None,
        "recaptcha_site_configured": RECAPTCHA_SITE_KEY is not None,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
