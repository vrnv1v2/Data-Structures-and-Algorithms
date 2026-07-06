from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        # 1. Count frequencies of each character
        counts = Counter(s)
        max_heap = [[-count, char] for char, count in counts.items()]
        heapq.heapify(max_heap)
        prev_item = None
        res = []
        while max_heap:
            # Pop the current absolute most frequent character
            count, char = heapq.heappop(max_heap)
            res.append(char)
            
            # Since we used 1 instance of it, decrement its remaining frequency
            count += 1 
            
            # If there was a character cooling off on the bench, it can now rejoin the heap
            if prev_item:
                heapq.heappush(max_heap, prev_item)
                prev_item = None
                
            # If the character we just used still has remaining instances left,
            # send it directly to the bench to cool off for 1 turn
            if count < 0:
                prev_item = [count, char]
                
        # 4. If the resulting string matches original length, we successfully rearranged it
        result_str = "".join(res)
        return result_str if len(result_str) == len(s) else ""