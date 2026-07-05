from collections import deque, defaultdict
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # Quick check: If the destination isn't in the list, it's impossible
        if endWord not in wordList:
            return 0
            
        # 1. Pre-process words into an implicit combination map 
        # e.g., mapping "h*t" -> ["hit", "hot"]
        L = len(beginWord)
        combo_dict = defaultdict(list)
        for word in wordList:
            for i in range(L):
                combo_dict[word[:i] + "*" + word[i+1:]].append(word)
                
        # 2. Standard Model 1 BFS Engine Setup
        # Queue stores: (current_word, current_path_length)
        queue = deque([(beginWord, 1)])
        visited = {beginWord}
        
        while queue:
            curr_word, level = queue.popleft()
            
            # Goal check
            if curr_word == endWord:
                return level
                
            # Explore neighbors by looking at all possible wildcard patterns
            for i in range(L):
                intermediate_word = curr_word[:i] + "*" + curr_word[i+1:]
                
                # Next states available from this wildcard match
                for neighbor in combo_dict[intermediate_word]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, level + 1))
                        
        return 0