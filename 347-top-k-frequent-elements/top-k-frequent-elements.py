class Solution(object):
    def topKFrequent(self, nums, k):
        mapper = {}
        for num in nums:
            mapper[num] = mapper.get(num, 0) + 1

        minHeap = []
        for num, freq in mapper.items():
            heappush(minHeap, (freq, num))
            if len(minHeap) > k:
                heappop(minHeap)            

        result = [num for freq, num in minHeap]
        return result
