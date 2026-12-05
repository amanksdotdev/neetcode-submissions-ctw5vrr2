class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_strs = []
        for s in strs:
            encoded_strs.append(f"{len(s)}#{s}")
        print(encoded_strs)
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
            j = j + 1
            while num > 0:
                j += 1
                num -= 1
            
            decoded_strs.append(s[i:j])
            i = j 
            # print(decoded_strs)


        return decoded_strs

