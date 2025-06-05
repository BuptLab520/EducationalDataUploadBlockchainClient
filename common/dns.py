import dns.resolver


def get_txt_records(domain):
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        txt_records = [r.to_text().strip('"') for r in answers]
        return txt_records
    except dns.resolver.NoAnswer:
        return []
    except dns.resolver.NXDOMAIN:
        print(f"域名 {domain} 不存在")
        return []
    except Exception as e:
        print(f"查询出错: {e}")
        return []