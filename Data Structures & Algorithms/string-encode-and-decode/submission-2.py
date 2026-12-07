class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs: 
            l = len(s)
            encoded_string += str(l) + "#" + s
        
        return encoded_string


    def decode(self, s: str) -> List[str]:

        i = 0
        decoded_list = []
        while i < len(s): 
            sub = ""
            # Construct number before the sharp
            if s[i] == "0": 
                i = i + 2 
                sub.append("")
                continue
            num = ""
            j = i
            while s[j] != "#": 
                num += s[j]
                j += 1
            
            num = int(num)

            k = 1
            while k <= num: 
                sub += s[j + k]
                k += 1
            
            decoded_list.append(sub)
            
            i = i + num + 2
        
        return decoded_list