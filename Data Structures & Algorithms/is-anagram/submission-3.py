class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_map, t_map = defaultdict(int), defaultdict(int)
        for c1, c2 in zip(s, t):
            s_map[c1] += 1
            t_map[c2] += 1

        for key, value in s_map.items():
            if s_map[key] != t_map[key]:
                return False
        return True
