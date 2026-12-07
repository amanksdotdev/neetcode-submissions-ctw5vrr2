class Solution:
    LENGTH_IDENTIFIER = "#"

    def encode(self, strs: List[str]) -> str:
        encoded_strs = []
        for s in strs:
            encoded_strs.append(f"{len(s)}{self.LENGTH_IDENTIFIER}{s}")
        return "".join(encoded_strs)

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != self.LENGTH_IDENTIFIER:
                j += 1
            
            length = int(s[i:j])
            j = j + 1
            decoded_str = s[j:j+length]
            decoded_strs.append(decoded_str)

            i = j + length
        
        return decoded_strs
