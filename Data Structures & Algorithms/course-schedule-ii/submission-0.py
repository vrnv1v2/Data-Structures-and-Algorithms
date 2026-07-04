class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph=defaultdict(list)
        count=[0]*(numCourses)
        res=[]
        for u,v in prerequisites:
            graph[v].append(u)
            count[u]+=1
        queue=deque()
        for i in range(numCourses):
            if count[i]==0:
                queue.append(i)
        while queue:
            curr=queue.popleft()
            res.append(curr)
            for c in graph[curr]:
                count[c]-=1
                if count[c]==0:
                    queue.append(c)
        if len(res)==numCourses:
            return res
        else:
            return []



        