import binascii
import hashlib
import json
import pickle
from typing import Optional

from eth_account import Account
from hdwallet import HDWallet
from mnemonic import Mnemonic
from ecies import encrypt, decrypt

def parent_address_to_mnemonic(parent_address):
    hash_object = hashlib.md5(parent_address.encode('utf-8'))
    hash_value = hash_object.digest()
    # 将哈希值转换为十六进制字符串
    hex_hash = binascii.hexlify(hash_value).decode('utf-8')
    # 将十六进制字符串转换为字节
    seed = bytes.fromhex(hex_hash)
    mnemonic_string = Mnemonic("english").to_mnemonic(seed)
    return mnemonic_string

def mnemonic_to_child_account(mnemonic_string, index):
    hdwallet: HDWallet = HDWallet(symbol="ETH", use_default_path=False)
    hdwallet.from_mnemonic(
        mnemonic=mnemonic_string, language="english", passphrase=None
    )
    hdwallet.from_index(0, hardened=True)
    hdwallet.from_index(0, hardened=True)
    hdwallet.from_index(0, hardened=True)
    hdwallet.from_index(0)
    hdwallet.from_index(index)
    return {
        'private_key': hdwallet.dumps()['private_key'],
        'public_key': hdwallet.dumps()['public_key'],
        'address': hdwallet.dumps()['addresses']['p2pkh'],
    }

def get_list_hash(list):
    hashed_strings = [hashlib.sha256(s.encode()).hexdigest() for s in list]
    concatenated_string = ''.join(hashed_strings)
    list_hash = hashlib.sha256(concatenated_string.encode()).hexdigest()
    return list_hash

def pow_mod(x, y, z):
    "Calculate (x ** y) % z efficiently"
    number = 1
    while y:
        if y & 1:
            number = number * x % z
        y >>= 1
        x = x * x % z
    return number

def get_uncompressed_key(compressed_key):
    Pcurve = 2 ** 256 - 2 ** 32 - 2 ** 9 - 2 ** 8 - 2 ** 7 - 2 ** 6 - 2 ** 4 - 1

    y_parity = int(compressed_key[:2]) - 2
    x = int(compressed_key[2:], 16)

    a = (pow_mod(x, 3, Pcurve) + 7) % Pcurve

    y = pow_mod(a, (Pcurve + 1) // 4, Pcurve)

    if y % 2 != y_parity:
        y = -y % Pcurve

    uncompressed_key = '04{:x}{:x}'.format(x, y)
    return uncompressed_key

def get_encrypt_dict(dict, public_key):
    public_key = "0x" + get_uncompressed_key(public_key)
    dict_bytes = json.dumps(dict).encode('utf-8')
    encrypt_dict = encrypt(public_key, dict_bytes)
    encrypt_dict = encrypt_dict.hex()
    return encrypt_dict

def get_decrypt_dict(encrypt_string, private_key):
    if private_key[:2] != "0x":
        private_key = "0x" + private_key
    encrypt_bytes = bytes.fromhex(encrypt_string)
    encrypt_bytes = decrypt(private_key, encrypt_bytes)
    decrypt_dict = encrypt_bytes.decode('utf-8')
    decrypt_dict = json.loads(decrypt_dict)
    return decrypt_dict
