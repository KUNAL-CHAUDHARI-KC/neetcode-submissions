# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        depth = 1

        left_dp = 0
        left_dp += self.maxDepth(root.left)

        right_dp = 0
        right_dp += self.maxDepth(root.right)
        
        depth += max(left_dp, right_dp)

        return depth
