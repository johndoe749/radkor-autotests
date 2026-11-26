import logging
from pathlib import Path
from core.config import Config
class Mask(logging.Filter):
    def filter(self, record):
        msg = record.getMessage()
        for secret in sorted(Config.secrets(), key=len, reverse=True):
            msg = msg.replace(secret, "********")
        record.msg, record.args = msg, ()
        return True
log = logging.getLogger("radkor")
log.setLevel(Config.level)
log.propagate = False
Path("logs").mkdir(exist_ok=True)
for handler in (logging.StreamHandler(), logging.FileHandler("logs/autotests.log", encoding="utf-8")):
    handler.addFilter(Mask())
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
