class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        _st = []
        _pairs = {
            "(": ")",
            "[": "]",
            "{": "}"
        }

        for p in s: 
            if p in _pairs: 
                _st.append(_pairs[p]) 
            elif not _st or p != _st.pop():
                return False
        return not _st 