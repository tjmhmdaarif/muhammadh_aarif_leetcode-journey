class Solution:
    def maskPII(self, s: str) -> str:
        if '@' in s:
            s_low = s.lower()
            name, domain = s_low.split('@', 1)
            return f"{name[0]}*****{name[-1]}@{domain}"
        digits = [ch for ch in s if ch.isdigit()]
        last4 = "".join(digits[-4:])
        country_code_len = len(digits) - 10
        local_mask = f"***-***-{last4}"

        if country_code_len == 0:
            return local_mask
        return f"+{'*' * country_code_len}-{local_mask}"