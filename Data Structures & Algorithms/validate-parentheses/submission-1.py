class Solution:
    def isValid(self, s: str) -> bool:
        _st = [] 
        _open = ["[", "{", "("]
        _close = {
            "]" : "[", 
            "}" : "{", 
            ")" : "(" 
        }

        if len(s) == 1: 
            return False
            
        for p in s: 
            if p in _open: 
                _st.append(p) 
            elif p in _close and _close[p] == _st[-1]: 
                _st.pop() 
            else: 
                return False

        return True  