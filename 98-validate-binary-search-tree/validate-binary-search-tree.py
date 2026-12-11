class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def validate(node, low, high):
            if not node:
                return True

            val = node.val
            # Enforce strict inequality against ancestral bounds
            if (low is not None and val <= low) or (high is not None and val >= high):
                return False

            # Left subtree: upper bound becomes current node's value
            # Right subtree: lower bound becomes current node's value
            return validate(node.left, low, val) and validate(node.right, val, high)

        return validate(root, None, None)