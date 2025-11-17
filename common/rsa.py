import base64
from cryptography import rsa, padding
from cryptography import hashes, serialization
from cryptography import InvalidSignature, InvalidKey
from common.my_logger import my_logger as logger


def generate_rsa_keys():
    
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()
    
    # 序列化为PEM格式
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    
    return private_pem.decode('utf-8'), public_pem.decode('utf-8')


def rsa_encrypt(content, public_key_pem):
    try:
        # 从PEM字符串加载公钥
        public_key = serialization.load_pem_public_key(
            public_key_pem.encode('utf-8')
        )
        
        # 加密（内容需为字节流，返回加密后的字节流）
        encrypted_bytes = public_key.encrypt(
            content.encode('utf-8'),
            padding.OAEP(           #OAEP-SHA256填充模式
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # 转为base64字符串返回
        return base64.b64encode(encrypted_bytes).decode('utf-8')
    except (InvalidKey, ValueError) as e:
        logger.warning(f'RSA加密失败: {str(e)}')
        return ''


def rsa_decrypt(encrypted_content, private_key_pem):
    """使用RSA私钥解密内容,采用OAEP-SHA256填充模式"""
    if not encrypted_content:
        return ''
    
    try:
        # 从PEM字符串加载私钥
        private_key = serialization.load_pem_private_key(
            private_key_pem.encode('utf-8'),
            password=None
        )
        
        # 解密（先base64解码，再解密）
        encrypted_bytes = base64.b64decode(encrypted_content)
        decrypted_bytes = private_key.decrypt(
            encrypted_bytes,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        return decrypted_bytes.decode('utf-8')
    except (InvalidKey, ValueError, TypeError) as e:
        logger.warning(f'RSA解密失败: {str(e)}')
        return ''