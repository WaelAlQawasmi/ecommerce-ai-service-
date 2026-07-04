import os
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
import jwt

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption(),
)
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)
os.environ['AUTH_PUBLIC_KEY'] = public_pem.decode('utf-8')
os.environ['AUTH_PRIVATE_KEY'] = private_pem.decode('utf-8')
os.environ.setdefault('APP_ENV', 'test')
os.environ.setdefault('DATABASE_URL', 'sqlite:///./test.db')

from app.core.security import auth_service
payload = {'sub': 'admin-user', 'roles': ['admin'], 'iat': 1, 'nbf': 1, 'exp': 9999999999}
token = jwt.encode(payload, private_pem.decode('utf-8'), algorithm='RS256')
print('public key present', bool(auth_service.public_key))
print(auth_service.decode_token(token))
