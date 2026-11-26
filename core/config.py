
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env", override=True)


class Config:
    base = os.getenv(
        "BASE_URL", "https://radkor-market.ru"
    ).rstrip("/")

    account = os.getenv("ACCOUNT_PATH", "/my-account.html")
    browser = os.getenv("BROWSER", "chromium")
    headless = os.getenv("HEADLESS", "false").lower() == "true"
    slow = int(os.getenv("SLOW_MO", "250"))
    timeout = int(os.getenv("TIMEOUT", "20000"))

    level = os.getenv("LOG_LEVEL", "INFO").upper()

    if level == "WARN":
        level = "WARNING"

    email = os.getenv("EMAIL", "").strip()
    username = os.getenv("USERNAME", "").strip()
    password = os.getenv("PASSWORD", "")

    query = os.getenv("PRODUCT_QUERY", "Руспанель")
    sku = os.getenv("PRODUCT_SKU", "RUS111406")

    first = os.getenv("FIRST_NAME", "")
    last = os.getenv("LAST_NAME", "")
    address = os.getenv("ADDRESS", "")
    phone = os.getenv("PHONE", "")

    allow_order = (
        os.getenv("ALLOW_REAL_ORDER", "false").lower() == "true"
    )

    @classmethod
    def secrets(cls):
        return [
            v for v in (
                cls.email,
                cls.username,
                cls.password,
                cls.first,
                cls.last,
                cls.address,
                cls.phone
            ) if v
        ]
