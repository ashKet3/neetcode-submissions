class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        bucket = {key: [] for key in arr2}

        temp = []
        for val in arr1:
            if val in bucket:
                bucket[val].append(val)
            else:
                temp.append(val)

        result = []
        for key in arr2:
            result.extend(bucket[key])
        result.extend(sorted(temp))
        return result
            