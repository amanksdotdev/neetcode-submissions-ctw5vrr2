class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_strs = []
        for s in strs:
            encoded_strs.append(f"{len(s)}#{s}")
        return "".join(encoded_strs)
            
            

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i + 1
            while s[j] != "#": 
                j+=1
            num = int(s[i:j])
            i = j + 1
            j = i + num
            decoded_strs.append(s[i:j])
            i = j 
        return decoded_strs

