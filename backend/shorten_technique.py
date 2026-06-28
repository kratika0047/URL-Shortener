import hashlib, random, string

class Validate_URL:

    def validate_long_URL(self, long_url):
        return long_url.startswith("http://") or long_url.startswith("https://")
        

class Shorten_Technique:
    @staticmethod
    def hash(long_url: str) -> str:
        return hashlib.md5(long_url.encode()).hexdigest()[:6]

    @staticmethod
    def random(long_url: str) -> str:
        return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

    @staticmethod
    def base62(long_url: str) -> str:
        # Simple base62 using hash
        chars = string.ascii_letters + string.digits
        num = int(hashlib.md5(long_url.encode()).hexdigest(), 16)
        short = ""
        while num > 0 and len(short) < 6:
            num, rem = divmod(num, 62)
            short += chars[rem]
        return short