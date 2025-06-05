import ipfshttpclient


class IPFSHandler:
    def __init__(self):
        try:
            self.client = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001/http')
        except Exception as e:
            print(f"无法连接到IPFS守护进程: {e}")
            self.client = None

    def upload_text(self, text):
        if not self.client:
            print("IPFS客户端未初始化")
            return None

        try:
            cid = self.client.add_str(text)
            # print(f"文本上传成功，CID: {cid}")
            return cid
        except Exception as e:
            print(f"上传失败: {e}")
            return None

    def download_text(self, cid):
        if not self.client:
            print("IPFS客户端未初始化")
            return None

        try:
            text_bytes = self.client.cat(cid)
            text = text_bytes.decode('utf-8')
            # print(f"文本下载成功")
            return text
        except Exception as e:
            print(f"下载失败: {e}")
            return None