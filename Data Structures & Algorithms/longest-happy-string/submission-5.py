class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        dic=defaultdict(int)
        heap=[]
        for count, char in [(a, 'a'), (b, 'b'), (c, 'c')]:
            if count > 0:
                heapq.heappush(heap, [-count, char])
        prev=None
        res=[]
        while heap:
            count,char=heapq.heappop(heap)
            if len(res)>=2 and res[-1]==char and res[-2]==char:
                if not heap:
                    break
                next_count,next_char=heapq.heappop(heap)
                res.append(next_char)
                next_count+=1
                if next_count<0:
                    heapq.heappush(heap, [next_count, next_char])
                heapq.heappush(heap, [count, char])
            else:
                res.append(char)
                count+=1
                if count < 0:
                    heapq.heappush(heap, [count, char])
        return "".join(res)
        