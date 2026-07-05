"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        mp={}
        queue=deque([node])
        mp[node]=Node(node.val)
        while queue:
            curr=queue.popleft()
            for c in curr.neighbors:
                if c not in mp:
                    mp[c]=Node(c.val)
                    queue.append(c)
                mp[curr].neighbors.append(mp[c])
        return mp[node]
        