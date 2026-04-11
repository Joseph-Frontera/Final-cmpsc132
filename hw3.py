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
        operator = "+-/*^"
        postfixStack = Stack()
        output = ""
        prec = {'+':1, '-':1, '*':2, '/':2, '^':3, '(':0}
        for op in "+-*/^()":
            txt = txt.replace(op, f" {op} ")
        
        chars = txt.split()
        last_type = None
        i = 0
        while i < len(chars):
            char = chars[i]
            if char == '-' and (last_type in ('op', '(', None)):
               
                if i + 1 < len(chars) and self._isNumber(chars[i+1]):
                    char = "-" + chars[i+1] 
                    i += 1 
                else:
                    return None

            if self._isNumber(char):
                if last_type in ('num', ')'): 
                    return None
                output += f"{float(char)} "
                last_type = 'num'

            elif char == '(':
                if last_type in ('num', ')'): 
                    return None
                postfixStack.push(char)
                last_type = '('

            elif char == ')':
                if last_type in ('op', '(', None): 
                    return None
                if postfixStack.isEmpty(): 
                    return None
                top = postfixStack.pop()
                while top != "(":
                    output += top + " "
                    if postfixStack.isEmpty(): 
                        return None
                    top = postfixStack.pop()
                last_type = ')'

            elif char in operator:
                if last_type in ('op', None, '('):
                    return None
                
                while (not postfixStack.isEmpty() and 
                       (prec[postfixStack.peek()] > prec[char] or 
                       (prec[postfixStack.peek()] == prec[char] and char != '^'))):
                    output += postfixStack.pop() + " "
                postfixStack.push(char)
                last_type = 'op'
            else:
                return None 
            
            i += 1 
        
        while not postfixStack.isEmpty():
            top = postfixStack.pop()
            if top == "(": return None 
            output += top + " "
            
        if last_type == 'op': 
            return None
        
        return output.strip()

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
        if not isinstance(self.__expr,str) or len(self.__expr)<=0:
            print("Argument error in calculate")
            return None
        test = self.getExpr
        postfix = self._getPostfix(test)
        if postfix == None:
            return None
       
        calcStack = Stack() 
        for char in postfix.split():
            if self._isNumber(char):
                calcStack.push(float(char))
            else:
                if len(calcStack) < 2: return None
                b = calcStack.pop()
                a = calcStack.pop()
                if char == '+': calcStack.push(a + b)
                elif char == '-': calcStack.push(a - b)
                elif char == '*': calcStack.push(a * b)
                elif char == '/': 
                    if b == 0: return None
                    calcStack.push(a / b)
                elif char == '^': calcStack.push(a ** b)
        

        if len(calcStack) != 1:
            return None
        return calcStack.pop()

pass
class AdvancedCalculator:
    '''
    >>> C = AdvancedCalculator()
    >>> C.states == {}
    True
    >>> C.setExpression('a = 5;b = 7 + a;a = 7;c = a + b;c = a * 0;return c')
    >>> C.calculateExpressions() == {'a = 5': {'a': 5.0}, 'b = 7 + a': {'a': 5.0, 'b': 12.0}, 'a = 7': {'a': 7.0, 'b': 12.0}, 'c = a + b': {'a': 7.0, 'b': 12.0, 'c': 19.0}, 'c = a * 0': {'a': 7.0, 'b': 12.0, 'c': 0.0}, '_return_': 0.0}
    True
    >>> C.states == {'a': 7.0, 'b': 12.0, 'c': 0.0}
    True
    >>> C.setExpression('x1 = 5;x2 = 7 * ( x1 - 1 );x1 = x2 - x1;return x2 + x1 ^ 3')
    >>> C.states == {}
    True
    >>> C.calculateExpressions() == {'x1 = 5': {'x1': 5.0}, 'x2 = 7 * ( x1 - 1 )': {'x1': 5.0, 'x2': 28.0}, 'x1 = x2 - x1': {'x1': 23.0, 'x2': 28.0}, '_return_': 12195.0}
    True
    >>> print(C.calculateExpressions())
    {'x1 = 5': {'x1': 5.0}, 'x2 = 7 * ( x1 - 1 )': {'x1': 5.0, 'x2': 28.0}, 'x1 = x2 - x1': {'x1': 23.0, 'x2': 28.0}, '_return_': 12195.0}
    >>> C.states == {'x1': 23.0, 'x2': 28.0}
    True
    >>> C.setExpression('x1 = 5 * 5 + 97;x2 = 7 * ( x1 / 2 );x1 = x2 * 7 / x1;return x1 * ( x2 - 5 )')
    >>> C.calculateExpressions() == {'x1 = 5 * 5 + 97': {'x1': 122.0}, 'x2 = 7 * ( x1 / 2 )': {'x1': 122.0, 'x2': 427.0}, 'x1 = x2 * 7 / x1': {'x1': 24.5, 'x2': 427.0}, '_return_': 10339.0}
    True
    >>> C.states == {'x1': 24.5, 'x2': 427.0}
    True
    >>> C.setExpression('A = 1;B = A + 9;C = A + B;A = 20;D = A + B + C;return D - A')
    >>> C.calculateExpressions() == {'A = 1': {'A': 1.0}, 'B = A + 9': {'A': 1.0, 'B': 10.0}, 'C = A + B': {'A': 1.0, 'B': 10.0, 'C': 11.0}, 'A = 20': {'A': 20.0, 'B': 10.0, 'C': 11.0}, 'D = A + B + C': {'A': 20.0, 'B': 10.0, 'C': 11.0, 'D': 41.0}, '_return_': 21.0}
    True
    >>> C.states == {'A': 20.0, 'B': 10.0, 'C': 11.0, 'D': 41.0}
    True
    >>> C.setExpression('A = 1;B = A + 9;2C = A + B;A = 20;D = A + B + C;return D + A')
    >>> C.calculateExpressions() is None
    True
    >>> C.states == {}
    True
    ''' 
    def __init__(self):
        self.expressions = ''
        self.states = {}
    def setExpression(self, expression):
        self.expressions = expression
        self.states = {}
    def _isVariable(self, word):
        '''
        >>> C = AdvancedCalculator()
        >>> C._isVariable('volume')
        True
        >>> C._isVariable('4volume')
        False
        >>> C._isVariable('volume2')
        True
        >>> C._isVariable('vol%2')
        False
        '''
        if word[0].isalpha() and word.isalnum():
            return True
        else:
            return False
        
        pass
    def _replaceVariables(self, expr):
        '''
        >>> C = AdvancedCalculator()
        >>> C.states = {'x1': 23.0, 'x2': 28.0}
        >>> C._replaceVariables('1')
        '1'
        >>> C._replaceVariables('105 + x')
        >>> C._replaceVariables('7 * ( x1 - 1 )')
        '7 * ( 23.0 - 1 )'
        >>> C._replaceVariables('x2 - x1')
        '28.0 - 23.0'
        '''
        vars = expr.split()
        new_vars = []

        for var in vars:
            if self._isVariable(var):
                if var in self.states:
                    new_vars.append(str(self.states[var]))
                else:
                    return None
            else:
                new_vars.append(var)
            
        return " ".join(new_vars)
   
   
    def calculateExpressions(self):
        self.states = {}
        calcObj = Calculator()
        progression = {}
    
        lines = self.expressions.split(';')
    
        for line in lines:
            line = line.strip()
            if line:
                if '=' in line:
                    parts = line.split('=')
                    var_name = parts[0].strip()
                    expr = parts[1].strip()
                    if not self._isVariable(var_name):
                        self.states = {}
                        return None
                
                    replaced = self._replaceVariables(expr)
                    if replaced is None:
                        self.states = {}
                        return None
                
                    calcObj.setExpr(replaced)
                    self.states[var_name] = calcObj.calculate
                    progression[line] = self.states.copy()
                
                else:
                    expr = line.replace('return', '').strip()
                
                    replaced = self._replaceVariables(expr)
                    if replaced is None:
                        self.states = {}
                        return None
                
                    calcObj.setExpr(replaced)
                    progression['_return_'] = calcObj.calculate
                
        return progression







    
#=============================================== Part II ==============================================
def run_tests():
    import doctest
    # Run tests in all docstrings
    doctest.testmod(verbose=True)
    # Run tests per function - Uncomment the next line to run doctest by function. Replace Stack with the name of the function you want to test
    #doctest.run_docstring_examples(Stack, globals(), name='HW3',verbose=True

if __name__ == "__main__":
    run_tests()