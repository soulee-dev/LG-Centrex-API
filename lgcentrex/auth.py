import hashlib
from .models import Credentials

def sha512_hex(s: str) -> str:
    return hashlib.sha512(s.encode("utf-8")).hexdigest()

def build_credentials(phone_id: str, web_password_plain: str) -> Credentials:
    return Credentials(phone_id=phone_id, pass_sha512=sha512_hex(web_password_plain))
