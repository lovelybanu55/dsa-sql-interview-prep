class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        if sorted(s)==sorted(t):
            return True
        return False
obj=Solution()
print(obj.isAnagram("madam","madam"))
print(obj.isAnagram("cat","rat"))