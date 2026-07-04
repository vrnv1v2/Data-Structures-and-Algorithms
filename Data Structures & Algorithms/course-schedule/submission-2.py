class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph=defaultdict(list)
        count=[0]*numCourses
        for u,v in prerequisites:
            graph[v].append(u)
            count[u]+=1
        queue=deque()
        for c in range(numCourses):
            if count[c]==0:
                queue.append(c)
        done=0
        while queue:
            curr=queue.popleft()
            done+=1
            for c in graph[curr]:
                count[c]-=1
                if count[c]==0:
                    queue.append(c)
        return done==numCourses

        