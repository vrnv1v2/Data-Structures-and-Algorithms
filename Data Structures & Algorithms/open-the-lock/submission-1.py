class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visited=set(deadends)
        if "0000" in visited:
            return -1
        if "0000"==target:
            return 0
        queue = deque([("0000", 0)])
        visited.add("0000")
        while queue:
            curr,steps=queue.popleft()
            if curr==target:
                return steps
            for i in range(4):
                digit=int(curr[i])
                for move in (-1,1):
                    new=(digit+move)%10
                    c=curr[:i]+str(new)+curr[i+1:]
                    if c not in visited:
                        visited.add(c)
                        queue.append((c,steps+1))
        return -1
        
        