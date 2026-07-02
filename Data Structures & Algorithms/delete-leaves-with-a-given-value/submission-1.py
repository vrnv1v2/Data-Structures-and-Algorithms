# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        if not root:
            return None
        stack=[root]
        mp={None:False}
        while stack:
            node=stack[-1]
            if node.left and node.left not in mp:
                stack.append(node.left)
            elif node.right and node.right not in mp:
                stack.append(node.right)
            else:
                node=stack.pop()
                if mp[node.left]:
                    node.left = None
                if mp[node.right]:
                    node.right = None
                if node.left is None and node.right is None and node.val == target:
                    mp[node] = True   
                else:
                    mp[node] = False
        return None if mp[root] else root


            

        