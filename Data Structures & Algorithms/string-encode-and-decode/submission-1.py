class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs: 
            l = len(s)
            encoded_string += str(l) + "#" + s
        
        return encoded_string


    def decode(self, s: str) -> List[str]:
        numeric_list = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

        i = 0
        decoded_list = []
        while i < len(s): 
            sub = ""
            # Construct number before the sharp
            if s[i] == "0": 
                decoded_list.append("")
                i = i + 2 
                continue
            
            num = ""
            j = i
            while s[j] != "#": 
                num += s[j]
                j += 1
            
            num = int(num)

            k = 1
            while k <= num: 
                sub += s[i + 1 + k]
                k += 1
            
            decoded_list.append(sub)
            
            i = i + num + 2
        
        return decoded_list

            


            
 
        