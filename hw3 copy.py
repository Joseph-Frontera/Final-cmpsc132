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
        try:
            attempt = float(txt)
            if type(attempt) == float:
                return True
        except ValueError:
            return False
    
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
        >>> x._getPostfix ('(2 * ( ( 5
          + 3) ^ 2 + (1 + 4 )))')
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

        # YOUR CODE STARTS HERE
        operator = "+-/*^"
        postfixStack = Stack()
        output = ""
        para_phase = False
        character_store = ""
        prec = {'+':1, '-':1, '*':2, '/':2, '^':3, '(':0}

        for char in txt:
            character_store += f"{char}"
            if char not in operator and self._isNumber == False and char not in ".()":
                return None

        # if it's part of a number, just keep building it
            if not (self._isNumber(char) or char == "."):

        # flush number
                num = character_store[:-1].strip()
                if num:
                    output += f"{float(num)} "
                character_store = char

                if char == "(":
                    postfixStack.push(char)
                    para_phase = True
                    character_store = ""

                elif char == ")":
            # pop until "(" (no break)
                    top = ""
                    while not postfixStack.isEmpty() and top != "(":
                        top = postfixStack.pop()
                        if top != "(":
                            output += top + " "
                    para_phase = False
                    character_store = ""

                elif char in operator:
                    prev_char = txt[txt.index(char)-1] if txt.index(char) > 0 else ""

                    if char == "-" and (prev_char in operator or prev_char == "(" or prev_char == " "):
                        character_store = "-"
                    else:
                        while (not postfixStack.isEmpty() and prec[postfixStack.peek()] >= prec[char]):
                            output += postfixStack.pop() + " "
                        postfixStack.push(char)
                        character_store = ""  
        num = character_store.strip()
        if num:
            output += f"{float(num)} "
        while not postfixStack.isEmpty():
            top = postfixStack.pop()
            if top == "(":
                return None
            output += top + " "

        return output.strip()







    
#=============================================== Part II ==============================================
def run_tests():
    import doctest
    # Run tests in all docstrings
    doctest.testmod(verbose=True)
    # Run tests per function - Uncomment the next line to run doctest by function. Replace Stack with the name of the function you want to test
    #doctest.run_docstring_examples(Stack, globals(), name='HW3',verbose=True
    

if __name__ == "__main__":
    run_tests()