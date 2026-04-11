# HW3
# REMINDER: The work in this assignment must be your own original work and must be completed alone.
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    def __str__(self):
        return "Node({})".format(self.value)
    __repr__ = __str__
#=============================================== Part I==============================================
class Stack:
    '''
    >>> x=Stack()
    >>> x.pop()
    >>> x.push(2)
    >>> x.push(4)
    >>> x.push(6)
    >>> x
    Top:Node(6)
    Stack:
    6
    4
    2
    >>> x.pop()
    6
    >>> x
    Top:Node(4)
    Stack:
    4
    2
    >>> len(x)
    2
    >>> x.peek()
    4
    '''
    def __init__(self):
        self.top = None
    def __str__(self):
        temp=self.top
        out=[]
        while temp:
            out.append(str(temp.value))
            temp=temp.next
        out='\n'.join(out)
        return ('Top:{}\nStack:\n{}'.format(self.top,out))
    __repr__=__str__
    def isEmpty(self):
        if self.top == None:
            return True
        else:
            return False
    def __len__(self):
        count = 0
        temp = self.top
        while temp != None:
            temp = temp.next 
            count += 1
        return count
    def push(self,value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        pass
    def pop(self):
        if self.isEmpty():
            return None
        popped = self.top
        self.top = self.top.next
        popped = popped.value
        return popped
        
    def peek(self):
        if self.isEmpty():
            return None
        else:
            return self.top.value
        pass
class Calculator:
    def __init__(self):
        self.__expr = None
    @property
    def getExpr(self):
        return self.__expr
    def setExpr(self, new_expr):
        if isinstance(new_expr, str):
            self.__expr=new_expr
        else:
            print('setExpr error: Invalid expression')
            return None
    def _isNumber(self, txt):
        '''
        >>> x=Calculator()
        >>> x._isNumber(' 2.560 ')
        True
        >>> x._isNumber('7 56')
        False
        >>> x._isNumber('2.56p')
        False
        '''
      
    
    def _getPostfix(self, txt):
        '''
        Required: _getPostfix must create and use a Stack for expression
        processing
        >>> x=Calculator()
        >>> x._getPostfix(' 2 ^ 4')
        '2.0 4.0 ^'
        >>> x._getPostfix(' 2 ')
        '2.0'
        >>> x._getPostfix('2.1 * 5 + 3 ^ 2 + 1 + 4.45')
        '2.1 5.0 * 3.0 2.0 ^ + 1.0 + 4.45 +'
        >>> x._getPostfix('2*5.34+3^2+1+4')
        '2.0 5.34 * 3.0 2.0 ^ + 1.0 + 4.0 +'
        >>> x._getPostfix('2.1 * 5 + 3 ^ 2 + 1 + 4')
        '2.1 5.0 * 3.0 2.0 ^ + 1.0 + 4.0 +'
        >>> x._getPostfix('( .5 )')
        '0.5'
        >>> x._getPostfix ('( ( 2 ) )')
        '2.0'
        >>> x._getPostfix ('2 * ( ( 5 +-3 ) ^ 2 + (1 + 4 ))')
        '2.0 5.0 -3.0 + 2.0 ^ 1.0 4.0 + + *'
        >>> x._getPostfix ('(2 * ( ( 5 + 3) ^ 2 + (1 + 4 )))')
        '2.0 5.0 3.0 + 2.0 ^ 1.0 4.0 + + *'
        >>> x._getPostfix ('((2 *((5 + 3) ^ 2 + (1 +4 ))))')
        '2.0 5.0 3.0 + 2.0 ^ 1.0 4.0 + + *'
        >>> x._getPostfix('2* ( -5 + 3 ) ^2+ ( 1 +4 )')
        '2.0 -5.0 3.0 + 2.0 ^ * 1.0 4.0 + +'
        >>> x._getPostfix('2 * 5 + 3 ^ + -2 + 1 + 4')
        >>> x._getPostfix(' 2 * 5 + 3 ^ * 2 + 1 + 4')
        >>> x._getPostfix('2 5')
        >>> x._getPostfix('25 +')
        >>> x._getPostfix(' 2 * ( 5 + 3 ) ^ 2 + ( 1 +4 ')
        >>> x._getPostfix(' 2 * ( 5 + 3 ) ^ 2 + ) 1 + 4 (')
        >>> x._getPostfix('2 * 5% + 3 ^ + -2 +1 +4')
        '''
        

    @property
    def calculate(self):
        '''
        calculate must call _getPostfix
        calculate must create and use a Stack to compute the final result as shown in the video lecture
        >>> x=Calculator()
        >>> x.setExpr('4 + 3 - 2')
        >>> x.calculate
        5.0
        >>> x.setExpr('-2 + 3.5')
        >>> x.calculate
        1.5
        >>> x.setExpr(' 4 + 3.65 - 2 / 2')
        >>> x.calculate
        6.65
        >>> x.setExpr('23 / 12 - 223 + 5.25 * 4 * 3423')
        >>> x.calculate
        71661.91666666667
        >>> x.setExpr('2-3*4')
        >>> x.calculate
        -10.0
        >>> x.setExpr('7^2^3')
        >>> x.calculate
        5764801.0
        >>> x.setExpr(' 3 * ((( 10 - 2*3 )) )')
        >>> x.calculate
        12.0
        >>> x.setExpr(' 8 / 4 * (3 - 2.45 * ( 4 - 2 ^ 3 ) ) + 3')
        >>> x.calculate
        28.6
        >>> x.setExpr('2 * ( 4 + 2 * ( 5 - 3 ^ 2 ) + 1 ) + 4')
        >>> x.calculate
        -2.0
        >>> x.setExpr(' 2.5 + 3 * (2 + ( 3.0) * ( 5^2-2 * 3 ^ ( 2 )) * ( 4 ) ) * ( 2 / 8 + 2 * ( 3 - 1 /3 ) ) - 2 / 3^ 2')
        >>> x.calculate
        1442.7777777777778
        >>> x.setExpr(" 4 ++ 3+ 2")
        >>> x.calculate
        >>> x.setExpr("4 3 +2")
        >>> x.calculate
        >>> x.setExpr('( 2 ) * 10 - 3 *( 2 - 3 * 2 ) )')
        >>> x.calculate
        >>> x.setExpr('( 2 ) * 10 - 3 * / ( 2 - 3 * 2 )')
        >>> x.calculate
        >>> x.setExpr(' ) 2 ( *10 - 3 * ( 2 - 3 * 2 ) ')
        >>> x.calculate
        >>> x.setExpr('( 3.5 ) ( 15 )')
        >>> x.calculate
        >>> x.setExpr('3 ( 5) - 15 + 85 ( 12)')
        >>> x.calculate
        >>> x.setExpr("( -2/6) + ( 5 ( ( 9.4 )))")
        >>> x.calculate
        '''
        







    
#=============================================== Part II ==============================================
def run_tests():
    import doctest
    # Run tests in all docstrings
    doctest.testmod(verbose=True)
    # Run tests per function - Uncomment the next line to run doctest by function. Replace Stack with the name of the function you want to test
    #doctest.run_docstring_examples(Stack, globals(), name='HW3',verbose=True

if __name__ == "__main__":
    run_tests()