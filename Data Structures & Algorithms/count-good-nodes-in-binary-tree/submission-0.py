# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, maxVal):
            count = 0
            if root is  None :
                return 0
            
            if root.val>= maxVal:
                count += 1
            maxVal = max(maxVal, root.val)
            count += dfs(root.left, maxVal)
            count += dfs(root.right, maxVal)
        
            return count
        return dfs(root, root.val)