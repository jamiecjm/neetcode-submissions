# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True

        if not p or not q:
            return False
        
        q1 = deque()
        q2 = deque()

        q1.append(p)
        q2.append(q)

        while q1 and q2:
            if len(q1) != len(q2):
                return False

            for i in range(len(q1)):
                node1, node2 = q1.popleft(), q2.popleft()

                if not node1 and not node2:
                    continue

                if not node1 or not node2:
                    return False

                if node1.val != node2.val:
                    return False

                q1.extend([node1.left, node1.right]) 
                q2.extend([node2.left, node2.right]) 

        return True

