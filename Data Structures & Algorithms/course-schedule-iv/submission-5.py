class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph=defaultdict(list)
        count=[0]*numCourses
        prereqs_of = [set() for _ in range(numCourses)]
        for u,v in prerequisites:
            graph[u].append(v)
            count[v]+=1
            prereqs_of[v].add(u)
        res=[]
        queue=deque()
        for i in range(numCourses):
            if count[i]==0:
                queue.append(i)
        while queue:
            curr=queue.popleft()
            for c in graph[curr]:
                prereqs_of[c].update(prereqs_of[curr])
                count[c]-=1
                if count[c]==0:
                    queue.append(c)
        ans = []
        for u, v in queries:
            # Check if u exists in the compiled prerequisite set of v
            ans.append(u in prereqs_of[v])
            
        return ans

        
        