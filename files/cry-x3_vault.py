# Peti besi selamat Gempita (dipulihkan daripada komputer riba yang dirampas)
import time, hashlib
from Crypto.Cipher import AES

def lock(secret: bytes) -> bytes:
    key = hashlib.sha256(str(int(time.time())).encode()).digest()[:16]
    iv = bytes(16)
    pad = 16 - len(secret) % 16
    return AES.new(key, AES.MODE_CBC, iv).encrypt(secret + bytes([pad]) * pad)

# Fail di bawah dikunci pada Hari Merdeka 2026 (31 Ogos 2026, waktu Malaysia, UTC+8),
# pada suatu masa selepas jam 09:00 pagi.
LOCKED = bytes.fromhex("959b3687278d9c42adfa92ac6021096723a9d8bf6e8de423d873b80822a44ff30ceaa96a3220819f130afaef6ff7db9d")
