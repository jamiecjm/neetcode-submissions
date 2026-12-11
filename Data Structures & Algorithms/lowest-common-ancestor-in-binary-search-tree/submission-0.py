# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        small = min(p.val, q.val)
        big = max(p.val, q.val)
        res = root
        queue = [root]

        while queue:
            node = queue.pop()
            if small < node.val and big > node.val:
                return node
            elif small == node.val or big == node.val:
                return node
            elif small > node.val:
                queue.append(node.right)
            else:
                queue.append(node.left)

        return res


        