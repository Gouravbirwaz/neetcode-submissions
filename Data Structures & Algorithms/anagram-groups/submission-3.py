class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # brouteforce apprach

        seen=dict()

        for word in strs:
            hash_word=self.create_hash("".join(sorted(word)))
            if hash_word in seen:
                seen[hash_word].append(word)
            else:
                seen[hash_word]=[word]
        return [val for key,val in seen.items()]
    
    def create_hash(self,word):
        h = 0

        for char in word:
            h = h * 31 + ord(char)

        return h