class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_set = set() # Space O(n)
        for n in nums:
            if n in nums_set:
                return True
            nums_set.add(n)
        return False
        
        # nums = [1, 3, 2, 2, 4, 3, 1]
        # nums_sorted = [1, 1, 2, 2, 3, 3, 4]

        # nums = [2, 3, 1, 4]
        # nums = [1, 2, 3, 4]

        # Sorting then comparing
        # Time: O(nlogn) + O(n) => O(nlogn)
        # Space: 0 + 0 => O(1)


        # Adding to Set => O(1)
        # Removing from Set => O(1)
        # Search from Set => O(1)
        # nums_set = {2, 3, 1, 4}
        
        # HashSet
        # Time: O(N)
        # Space: O(N)