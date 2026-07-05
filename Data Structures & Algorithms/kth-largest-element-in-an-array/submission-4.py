class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap=[]
        for num in nums:
            heapq.heappush(heap, num)
            
            # 3. Maintain the strict K-size window invariant
            if len(heap) > k:
                heapq.heappop(heap) # Evicts the smallest element out of our current top-K
                
        # The smallest element inside our top-K window is perfectly the K-th largest
        return heap[0]
        