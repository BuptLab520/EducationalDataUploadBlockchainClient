

class SEContract:
    def __init__(self, w3, contract_address, private_key):
        self.contract_address = contract_address
        self.contract_abi = [
            {
                "inputs": [
                    {
                        "internalType": "address",
                        "name": "SEA",
                        "type": "address"
                    }
                ],
                "name": "GetSE",
                "outputs": [
                    {
                        "components": [
                            {
                                "internalType": "address",
                                "name": "SEA",
                                "type": "address"
                            },
                            {
                                "internalType": "string",
                                "name": "IPFSA",
                                "type": "string"
                            }
                        ],
                        "internalType": "struct SE[]",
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
                        "internalType": "address",
                        "name": "SEA",
                        "type": "address"
                    },
                    {
                        "internalType": "string",
                        "name": "IPFSA",
                        "type": "string"
                    }
                ],
                "name": "StoreSE",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            }
        ]
        self.w3 = w3
        self.account = w3.eth.account.from_key(private_key)
        self.contract = self.w3.eth.contract(address=self.contract_address, abi=self.contract_abi)
        self.w3.eth.default_account = self.account.address

    def store_SE(self, IPFSA, SEA):
        hash = self.contract.functions.StoreSE(SEA, IPFSA).transact()
        return hash

    def get_SE(self, SEA):
        result = self.contract.functions.GetSE(SEA).call()
        return result