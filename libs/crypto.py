from passlib.handlers import bcrypt

from .abstraction import ICryptography

class PasslibCrypto(ICryptography):
    ROUNDS=12
    BCRYPT_VERSION='2b'
    SALT="eb0e46bbc8df4b1e70ad63"

    def __int__(self):
        pass
    
    def encrypt(self, message: str) -> str:
        return bcrypt.bcrypt.hash(message)

    def is_matching(self, source: str, target: str) -> bool:
        return bcrypt.bcrypt.verify(source, target)
