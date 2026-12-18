class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:  
        m = Counter(magazine)
        for x in ransomNote:
            if x not in m.keys() or m[x]==0:
                return False
            else:
                m[x] = m[x]-1
        return True
            
        