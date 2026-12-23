# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # idea is to find the height of each node is the sum of heights below it 
        # the longest path through a given node is 
        # because it's a binary tree - so the longest path through any node must come from the leaves
        # but we still need memory of the best node observed
        best = 0
        def height(node: Optional[TreeNode]) -> int: 
            if not node: 
                return 0
            nonlocal best

            l = height(node.left)
            r = height(node.right)

            best = max(best, l + r)

            return 1 + max(l, r)

        height(root)
        return best


