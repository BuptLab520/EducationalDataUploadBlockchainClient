

class LEContract:
    def __init__(self, w3, contract_address, private_key):
        self.contract_address = contract_address
        self.contract_abi = [
            {
                "anonymous": False,
                "inputs": [
                    {
                        "indexed": False,
                        "internalType": "address",
                        "name": "OCA",
                        "type": "address"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "EDT",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "IPFSA",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "EDH",
                        "type": "string"
                    },
                    {
                        "indexed": False,
                        "internalType": "string",
                        "name": "LEALA",
                        "type": "string"
                    }
                ],
                "name": "LEStored",
                "type": "event"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "EDH",
                        "type": "string"
                    }
                ],
                "name": "GetLE1",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "OCA",
                                "type": "address"
                            },
                            {
                                "internalType": "string",
                                "name": "EDT",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "IPFSA",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "EDH",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "LEA",
                                "type": "string"
                            }
                        ],
                        "internalType": "struct LE",
                        "name": "",
                        "type": "tuple"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [
                    {
                        "internalType": "string",
                        "name": "LEA",
                        "type": "string"
                    }
                ],
                "name": "GetLE2",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "OCA",
                                "type": "address"
                            },
                            {
                                "internalType": "string",
                                "name": "EDT",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "IPFSA",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "EDH",
                                "type": "string"
                            },
                            {
                                "internalType": "string",
                                "name": "LEA",
                                "type": "string"
                            }
                        ],
                        "internalType": "struct LE[]",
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
                        "name": "EDT",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "IPFSA",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "EDH",
                        "type": "string"
                    },
                    {
                        "internalType": "string",
                        "name": "LEA",
                        "type": "string"
                    },
                    {
                        "internalType": "uint256",  
                        "name": "timestamp",
                        "type": "uint256"
                    },
                    {
                        "internalType": "bytes16",  
                        "name": "nonce",
                        "type": "bytes16"
                    }
                ],
                "name": "StoreLE",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            }
        ]
        self.w3 = w3
        self.account = w3.eth.account.from_key(private_key)
        self.contract = self.w3.eth.contract(address=self.contract_address, abi=self.contract_abi)
        self.w3.eth.default_account = self.account.address

    def store_LE(self, EDT, EDH, IPFSA, LEA, timestamp, nonce):
        hash = self.contract.functions.StoreLE(EDT, IPFSA, EDH, LEA, timestamp, nonce).transact()
        return hash

    def get_LE1(self, EDH):
        result = self.contract.functions.GetLE1(EDH).call()
        return result

    def get_LE2(self, LEA):
        result = self.contract.functions.GetLE2(LEA).call()
        return result