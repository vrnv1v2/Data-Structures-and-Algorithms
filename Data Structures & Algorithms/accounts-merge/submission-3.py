class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph=defaultdict(list)
        email_to_name = {}
        for account in accounts:
            name=account[0]
            first=account[1]
            for email in account[1:]:
                email_to_name[email]=name
                graph[first].append(email)
                graph[email].append(first)
        visited=set()
        res=[]
        for email in email_to_name:
            if email not in visited:
                queue=deque([email])
                visited.add(email)
                local=[]
                while queue:
                    curr=queue.popleft()
                    local.append(curr)
                    for neighbor in graph[curr]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)
                            
               
                local.sort()
                res.append([email_to_name[email]] + local)
                
        return res


        