import crypt
from hashlib import pbkdf2_hmac
import secret

salt = secrets.token_bytes(16)
digest = scrypt(password, salt=salt, key_len=32, N=2**17, r=8, p=1)
