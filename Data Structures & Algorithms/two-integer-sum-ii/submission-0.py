class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # map has pair: number - index + 1
        num_map = {}

        ''' 
        * if target - current number exists in map (non-equal indices),
        return map value at number and current index + 1
        * If target - current number doesn't exist, add number for key and
        index + 1 for value
        '''
        for i in range(len(numbers)):
            if target - numbers[i] in num_map.keys():
                return [num_map[target-numbers[i]], i+1]
            else:
                num_map[numbers[i]] = i + 1