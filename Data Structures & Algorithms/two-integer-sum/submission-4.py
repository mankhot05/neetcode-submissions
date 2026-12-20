class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # iterate through list 
            # add the current number to map
            # if target current number in map, return those two indices 
                # label: key as the number, value as the index 
            # else continue through list 
        # return false 

        maps = {}
        for index, num in enumerate(nums):
            key = target - num
            if key in maps and maps.get(key) != index:
                return [maps.get(key), index] 
            maps[num] = index
        return [0,0]
            
        