# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        stack=[root]
        mp={None:(0,0)}
        while stack:
            node=stack[-1]
            if node.left and node.left not in mp:
                stack.append(node.left)
            
            elif node.right and node.right not in mp:
                stack.append(node.right)
            else:
                node=stack.pop()
                left_rob, left_skip = mp[node.left]
                right_rob, right_skip = mp[node.right]
                rob_it = node.val + left_skip + right_skip
                skip_it = max(left_rob, left_skip) + max(right_rob, right_skip)
                mp[node] = (rob_it, skip_it)
        return max(mp[root])
        