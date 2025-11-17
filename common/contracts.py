import time
import os
import hashlib
import uuid
from typing import Tuple
from web3 import Web3
from common.my_logger import my_logger as logger
from common.utils import get_dict_hash  


class BlockchainTransactionUtils:  
    def __init__(self, ses_seed: str):
        
        self.ses_seed = ses_seed
        self.TIME_WINDOW = 300  # 5分钟时间窗口(秒)

    def generate_timestamp_nonce(self) -> Tuple[int, str]:
        
        # 生成当前时间戳(秒级)
        timestamp = int(time.time())
        
        # 基于SES生成唯一Nonce(KeyGen算法实现)
        # 1. 组合SES种子、时间戳和随机UUID确保唯一性
        nonce_material = f"{self.ses_seed}-{timestamp}-{uuid.uuid4()}"
        # 2. SHA256哈希后取前16字节(128位)
        nonce = hashlib.sha256(nonce_material.encode()).digest()[:16].hex()
        
        return timestamp, nonce

    def validate_timestamp(self, tx_timestamp: int, block_timestamp: int) -> bool:
        
        time_diff = abs(block_timestamp - tx_timestamp)
        if time_diff > self.TIME_WINDOW:
            logger.warning(f"时间戳验证失败 - 交易时间戳:{tx_timestamp}, 区块时间戳:{block_timestamp}, 差值:{time_diff}秒")
            return False
        return True


class EnhancedSEContract:   
    def __init__(self, w3: Web3, contract_address: str, private_key: str, ses_seed: str):
        self.w3 = w3
        self.contract_address = contract_address
        self.private_key = private_key
        self.account = w3.eth.account.from_key(private_key)
        self.tx_utils = BlockchainTransactionUtils(ses_seed)
        
        # 合约ABI(时间戳和Nonce参数)
        self.contract_abi = [
            {
                "inputs": [
                    {"internalType": "address", "name": "SEA", "type": "address"},
                    {"internalType": "string", "name": "IPFSA", "type": "string"},
                    {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
                    {"internalType": "bytes16", "name": "nonce", "type": "bytes16"}
                ],
                "name": "StoreSE",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            
            {
                "inputs": [{"internalType": "address", "name": "SEA", "type": "address"}],
                "name": "GetSE",
                "outputs": [
                    {
                        "components": [
                            {"internalType": "address", "name": "SEA", "type": "address"},
                            {"internalType": "string", "name": "IPFSA", "type": "string"},
                            {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
                            {"internalType": "bytes16", "name": "nonce", "type": "bytes16"}
                        ],
                        "internalType": "struct SE[]",
                        "name": "",
                        "type": "tuple[]"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            }
        ]
        
        self.contract = self.w3.eth.contract(
            address=Web3.to_checksum_address(contract_address),
            abi=self.contract_abi
        )
        self.w3.eth.default_account = self.account.address

    def store_SE(self, sea: str, ipfsa: str) -> str:
        
        try:
            # 生成时间戳和Nonce
            timestamp, nonce = self.tx_utils.generate_timestamp_nonce()
            
            # 发送交易
            tx_hash = self.contract.functions.StoreSE(
                Web3.to_checksum_address(sea),
                ipfsa,
                timestamp,
                bytes.fromhex(nonce)  # 转换为bytes16类型
            ).transact()
            
            # 等待交易上链后验证时间戳
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            block = self.w3.eth.get_block(tx_receipt['blockNumber'])
            block_timestamp = block['timestamp']
            
            if not self.tx_utils.validate_timestamp(timestamp, block_timestamp):
                logger.error(f"SE交易{tx_hash.hex()}时间戳超出有效窗口")
                return ""
            
            logger.info(f"SE数据上传成功,交易哈希:{tx_hash.hex()}")
            return tx_hash.hex()
            
        except Exception as e:
            logger.error(f"SE上传失败: {str(e)}")
            return ""


class EnhancedLEContract:    
    def __init__(self, w3: Web3, contract_address: str, private_key: str, ses_seed: str):
        self.w3 = w3
        self.contract_address = contract_address
        self.private_key = private_key
        self.account = w3.eth.account.from_key(private_key)
        self.tx_utils = BlockchainTransactionUtils(ses_seed)
        
        # 合约ABI(时间戳和Nonce参数)
        self.contract_abi = [
            {
                "inputs": [
                    {"internalType": "string", "name": "EDT", "type": "string"},
                    {"internalType": "string", "name": "IPFSA", "type": "string"},
                    {"internalType": "string", "name": "EDH", "type": "string"},
                    {"internalType": "string", "name": "LEA", "type": "string"},
                    {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
                    {"internalType": "bytes16", "name": "nonce", "type": "bytes16"}
                ],
                "name": "StoreLE",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            # 保留原有查询接口
            {
                "inputs": [{"internalType": "string", "name": "EDH", "type": "string"}],
                "name": "GetLE1",
                "outputs": [
                    {
                        "components": [
                            {"internalType": "address", "name": "OCA", "type": "address"},
                            {"internalType": "string", "name": "EDT", "type": "string"},
                            {"internalType": "string", "name": "IPFSA", "type": "string"},
                            {"internalType": "string", "name": "EDH", "type": "string"},
                            {"internalType": "string", "name": "LEA", "type": "string"},
                            {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
                            {"internalType": "bytes16", "name": "nonce", "type": "bytes16"}
                        ],
                        "internalType": "struct LE",
                        "name": "",
                        "type": "tuple"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            }
        ]
        
        self.contract = self.w3.eth.contract(
            address=Web3.to_checksum_address(contract_address),
            abi=self.contract_abi
        )
        self.w3.eth.default_account = self.account.address

    def store_LE(self, edt: str, edh: str, ipfsa: str, lea: str) -> str:
        
        try:
            # 生成时间戳和Nonce
            timestamp, nonce = self.tx_utils.generate_timestamp_nonce()
            
            # 发送交易
            tx_hash = self.contract.functions.StoreLE(
                edt,
                ipfsa,
                edh,
                lea,
                timestamp,
                bytes.fromhex(nonce)  # 转换为bytes16类型
            ).transact()
            
            # 等待交易上链后验证时间戳
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            block = self.w3.eth.get_block(tx_receipt['blockNumber'])
            block_timestamp = block['timestamp']
            
            if not self.tx_utils.validate_timestamp(timestamp, block_timestamp):
                logger.error(f"LE交易{tx_hash.hex()}时间戳超出有效窗口")
                return ""
            
            logger.info(f"LE数据上传成功,交易哈希:{tx_hash.hex()}")
            return tx_hash.hex()
            
        except Exception as e:
            logger.error(f"LE上传失败: {str(e)}")
            return ""