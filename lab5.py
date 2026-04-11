class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
    def __str__(self):
        return ("Node({})".format(self.value))
    __repr__ = __str__
class BinarySearchTree:
    """
    >>> my_tree = BinarySearchTree()
    >>> my_tree.isEmpty()
    True
    >>> my_tree.isBalanced
    True
    >>> my_tree.insert(9)
    >>> my_tree.insert(5)
    >>> my_tree.insert(14)
    >>> my_tree.insert(4)
    >>> my_tree.insert(6)
    >>> my_tree.insert(5.5)
    >>> my_tree.insert(7)
    >>> my_tree.insert(25)
    >>> my_tree.insert(23)
    >>> my_tree.getMin
    4
    >>> my_tree.getMax
    25
    >>> 67 in my_tree
    False
    >>> 5.5 in my_tree
    True
    >>> my_tree.isEmpty()
    False
    >>> my_tree.getHeight(my_tree.root) # Height of the tree
    3
    >>> my_tree.getHeight(my_tree.root.left.right)
    1
    >>> my_tree.getHeight(my_tree.root.right)
    2
    >>> my_tree.getHeight(my_tree.root.right.right)
    1
    >>> my_tree.isBalanced
    False
    >>> my_tree.insert(10)
    >>> my_tree.isBalanced
    True
    """
    def __init__(self):
        self.root = None
    def insert(self, value):
        if self.root is None:
            self.root=Node(value)
        else:
            self._insert(self.root, value)
    def _insert(self, node, value):
        if(value<node.value):
            if(node.left==None):
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if(node.right==None):
                node.right = Node(value)
            else:
                self._insert(node.right, value)
    def isEmpty(self):
        if self.root == None:
            return True
        else:
            return False
        pass
    @property
    def getMin(self):
        if self.isEmpty():
            return None
        node = self.root
        while node.left is not None:
            node = node.left
        return node.value

    # YOUR CODE STARTS HERE
        pass
    @property
    def getMax(self):
        if self.isEmpty():
            return None
        node = self.root
        while node.right is not None:
            node = node.right
        return node.value
        pass
    def __contains__(self,value):
        if self.isEmpty():
            return False
        x = self.root
        while x is not None:
            if x.value > value:
                x = x.left
            elif x.value == value:
                return True
            else:
                x = x.right
        return False


        
    def getHeight(self, node):
        if node is None:
            return -1
        left =self.getHeight(node.right)
        right = self.getHeight(node.left)

        if left > right:
            return 1 + left
        else:
            return 1 + right

    @property
    def isBalanced(self): # Do not modify this method

        return self.isBalanced_helper(self.root)
    def isBalanced_helper(self, node):
        if node is None:
            return True
        left_height = self.getHeight(node.left)
        right_height = self.getHeight(node.right)

        balance = left_height - right_height
        if balance <=1 and balance>=-1 and self.isBalanced_helper(node.left) and self.isBalanced_helper(node.right):
            return True
        else:
            return False
       


def run_tests():
    import doctest
    doctest.testmod(verbose=True)
if __name__ == "__main__":
    run_tests()