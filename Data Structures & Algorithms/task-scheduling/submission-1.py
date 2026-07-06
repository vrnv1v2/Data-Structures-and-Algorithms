from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_heap = [-count for count in counts.values()]
        heapq.heapify(max_heap)
        
        # Stores: (remaining_count, time_it_can_run_again)
        cooling_queue = deque()
        time = 0
        
        while max_heap or cooling_queue:
            time += 1
            
            # 1. Check if any task has finished its full cooling period
            if cooling_queue and cooling_queue[0][1] == time:
                rem_count, _ = cooling_queue.popleft()
                heapq.heappush(max_heap, rem_count)
            
            # 2. Execute the highest priority available task
            if max_heap:
                # +1 brings a negative count closer to 0
                rem_count = heapq.heappop(max_heap) + 1
                
                # 3. If it needs to run again, calculate its true wake-up time
                if rem_count < 0:
                    # Current time + n cooling steps + 1 step to actually run
                    cooling_queue.append((rem_count, time + n + 1))
                    
        return time