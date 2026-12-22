# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.highest = float("-inf")
        self.gain(root)
        return self.highest

    def gain(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        left = max(0, self.gain(node.left))
        right = max(0, self.gain(node.right))
        self.highest = max(self.highest, left + right + node.val)
        return node.val + max(left, right)