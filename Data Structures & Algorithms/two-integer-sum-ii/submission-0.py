class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set = set(nums)
        max_len = 0

        for num in hash_set:
            if num - 1 not in hash_set:  # start of sequence
                curr = num
                curr_len = 1

                while curr + 1 in hash_set:
                    curr += 1
                    curr_len += 1

                max_len = max(max_len, curr_len)

        return max_len
