from json import loads

from web3 import Web3
from web3.middleware import construct_sign_and_send_raw_middleware


class LRCertContract:
    def __init__(self, w3, contract_address, private_key):
        self.contract_address = contract_address
        self.contract_abi = [
            {
                "anonymous": False,
                "inputs": [
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "DataType",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "LRHash",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "address",
                        "name": "FromAddress",
                        "type": "address"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "EncryptLR",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "LearnSign",
                        "type": "string"
                    }
                ],
                "name": "LRCertStored",
                "type": "event"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "LRHash",
                        "type": "string"
                    }
                ],
                "name": "GetLRCert1",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "FromAddress",
                                "type": "address"
                            },
                            {
                                "internalType": "string",
                                "name": "DataType",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "EncryptLR",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "LearnSign",
                                "type": "string"
                            }
                        ],
                        "internalType": "struct LRCert1[]",
                        "name": "",
                        "type": "tuple[]"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "LearnSign",
                        "type": "string"
                    }
                ],
                "name": "GetLRCert2",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "FromAddress",
                                "type": "address"
                            },
                            {
                                "internalType": "string",
                                "name": "DataType",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "EncryptLR",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "LRHash",
                                "type": "string"
                            }
                        ],
                        "internalType": "struct LRCert2[]",
                        "name": "",
                        "type": "tuple[]"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "LearnSign",
                        "type": "string"
                    }
                ],
                "name": "GetShareCert1",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "FromAddress",
                                "type": "address"
                            },
                            {
                                "internalType": "string[]",
                                "name": "EncryptShare",
                                "type": "string[]"
                            }
                        ],
                        "internalType": "struct ShareCert1[]",
                        "name": "",
                        "type": "tuple[]"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "DataType",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "LRHash",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "EncryptLR",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "LearnSign",
                        "type": "string"
                    }
                ],
                "name": "StoreLRCert",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            {
                "inputs": [
                    {
                        "internalType": "string[]",
                        "name": "EncryptShare",
                        "type": "string[]"
                    },
                    {
                        "internalType": "string",
                        "name": "LearnSign",
                        "type": "string"
                    }
                ],
                "name": "StoreShareCert",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            }
        ]
        self.w3 = w3
        self.account = w3.eth.account.from_key(private_key)
        # self.w3.middleware_onion.add(construct_sign_and_send_raw_middleware(self.account))
        self.contract = self.w3.eth.contract(address=self.contract_address, abi=self.contract_abi)
        self.w3.eth.default_account = self.account.address
        # print(self.w3.eth.block_number)
        # print(self.account.address)
        # print(self.w3.eth.accounts)

    def store_LRCert(self, DataType, LRHash, EncryptLR, LearnSign):
        hash = self.contract.functions.StoreLRCert(DataType, LRHash, EncryptLR, LearnSign).transact()
        return hash

    def get_LRCert1(self, LRHash):
        result = self.contract.functions.GetLRCert1(LRHash).call()
        return result

    def get_LRCert2(self, LearnSign):
        result = self.contract.functions.GetLRCert2(LearnSign).call()
        return result

    def store_ShareCert(self, EncryptShare, LearnSign):
        hash = self.contract.functions.StoreShareCert(EncryptShare, LearnSign).transact()
        return hash

    def get_ShareCert1(self, LearnSign):
        result = self.contract.functions.GetShareCert1(LearnSign).call()
        return result
