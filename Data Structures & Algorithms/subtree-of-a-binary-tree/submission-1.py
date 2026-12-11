# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(root: Optional[TreeNode], subRoot: Optional[TreeNode], parentMatches: bool):
            if not root and not subRoot:
                return True

            if not root or not subRoot:
                return False

            if root.val == subRoot.val:
                if dfs(root.left, subRoot.left, True) and dfs(root.right, subRoot.right, True):
                    return True

            if parentMatches:
                return False

            return dfs(root.left, subRoot, False) or dfs(root.right, subRoot, False)

        return dfs(root, subRoot, False)