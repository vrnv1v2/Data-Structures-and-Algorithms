class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res=[]
        for x, y in points:
            res.append([math.sqrt(math.pow(x, 2) + math.pow(y, 2)),(x,y)])
        heap=[]
        for i,j in res:
            heapq.heappush(heap,[-1*i,j])
            if len(heap)>k:
                heapq.heappop(heap)
        return [pair for dist, pair in heap]
    

        

        