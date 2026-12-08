class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        candidates = sorted(set(nums))
        result = []
        path = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return

            for i in range(start, len(candidates)):
                num = candidates[i]
                if num > remaining:
                    break

                path.append(num)
                backtrack(i, remaining - num)
                path.pop()

        backtrack(0, target)
        return result