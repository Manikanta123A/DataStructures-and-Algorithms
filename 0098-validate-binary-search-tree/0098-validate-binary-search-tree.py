# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def node_check(node,lower_bound, upper_bound):
            if not node:
                return True
            if node.val>= upper_bound or node.val<= lower_bound:
                return False
            left = node_check(node.left, lower_bound, node.val) 
            right = node_check(node.right,node.val, upper_bound)
            return left and right 
            
        return node_check(root, -float('inf'),float('inf'))