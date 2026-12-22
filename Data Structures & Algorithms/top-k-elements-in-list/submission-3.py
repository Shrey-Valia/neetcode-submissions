class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        output = []
        for i in nums:
            if i in map:
                map[i] = map[i]+1
            else:
                map[i] = 1
        map = sorted(map, key=map.get, reverse = True)
        print(map)
        for i in range(k):
            output.append(map[i])
        return output
