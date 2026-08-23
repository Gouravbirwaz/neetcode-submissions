class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # brouteforce apprach

        seen=dict()

        for word in strs:
            sorted_word="".join(sorted(word))
            if sorted_word in seen:
                seen[sorted_word].append(word)
            else:
                seen[sorted_word]=[word]
        return [value for key,value in seen.items()]