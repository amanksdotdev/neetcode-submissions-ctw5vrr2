class Solution:
    DELIMITTER = '#' 
    def encode(self, strs: List[str]) -> str:
        encoded_strs = []
        for s in strs:
            encoded_strs.append(f'{len(s)}{self.DELIMITTER}{s}')
        return "".join(encoded_strs)

    def decode(self, s: str) -> List[str]:
        n = len(s)
        decoded_strs = []
        i = 0 
        while i < n:
            j = i 
            while s[j] != self.DELIMITTER:
                j += 1
            
            length = int(s[i:j])
            
            j = j + 1
            word = s[j:j+length]
            decoded_strs.append(word)

            i = j + length
        
        return decoded_strs

