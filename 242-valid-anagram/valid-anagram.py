class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
  
        len_s = len(s)-1 

        i = 0
        anag_dict = {}

        while i <= len(s)-1:

            if s[i] not in anag_dict:
                anag_dict[s[i]] = 0

            anag_dict[s[i]] +=1

            i+= 1

        #print(anag_dict)
        j = 0 
        while j <= len(s)-1:

            if t[j] not in anag_dict:
                return False

            if t[j] in anag_dict:
                anag_dict[t[j]] -= 1

        #print(anag_dict[t[j]])
            if anag_dict[t[j]] < 0:
                return False
            j += 1

        return True