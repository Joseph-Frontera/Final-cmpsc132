
class Complex:

    def __init__(self,r,i):

        self._real = r

        self._imag = i

 

    def __str__(self):

        """Display complex number"""

        if self._imag>=0:

           return f"{self._real} + {self._imag}i"

        else:

           return f"{self._real} - {abs(self._imag)}i"

 

    __repr__ = __str__

 

    def conjugate(self):

        return Complex(self._real, -1*self._imag)

 

    def __mul__(self, other):

        if isinstance(other, Complex):

            real_part = self._real*other._real - self._imag*other._imag

            imag_part = self._imag*other._real + self._real*other._imag

            ans = Complex(real_part, imag_part)

        else:

            real_part = self._real*other

            imag_part = self._imag*other

            ans = Complex(real_part, imag_part)

        return ans

 

    def __rmul__(self, other):

        return self*other

class Real(Complex):
    """
    >>> x = Real(3) 
    >>> int(x) * [1,2,3] 
    [1, 2, 3, 1, 2, 3, 1, 2, 3]
    >>> y = int(x) 
    >>> y
    3
    >>> isinstance(y, int) 
    True
    >>> isinstance(y, Real) 
    False
    >>> z = float(x)        
    >>> z                   
    3.0
    >>> isinstance(z, float) 
    True
    >>> isinstance(z, Real)  
    False
    """


    def __init__(self, value):
        super().__init__(value, 0)
    
    def __mul__(self, other):
        """
        >>> x = Real(3)
        >>> y = Real(8) 
        >>> z = Complex(2, 5) 
        >>> op1 = x * y  
        >>> print(op1) 
        24 + 0i
        >>> type(op1)
        <class '__main__.Real'>
        >>> op2 = x * 2 
        >>> print(op2) 
        6 + 0i
        >>> type(op2)   
        <class '__main__.Real'>
        >>> op3 = 2 * y 
        >>> print(op3) 
        16 + 0i
        >>> type(op3)   
        <class '__main__.Real'>
        >>> op4 = x * z 
        >>> print(op4) 
        6 + 15i
        >>> type(op4)   
        <class '__main__.Complex'>
        """
        if isinstance(other, Real):

            real_part = self._real*other._real - self._imag*other._imag
            ans = Real(real_part)
        else:
            if isinstance(other, Complex):

                ans = super().__mul__(other)
            else:
                ans = Real(self._real * other)
        

        return ans
    
    def __eq__(self, other):

        ''' Returns True if other is a Real object that has the same value or if other is
            a Complex object with _imag=0 and same value for _real, False otherwise

            >>> Real(4) == Real(4)
            True
            >>> Real(4) == Real(4.0)
            True
            >>> Real(5) == Complex(5, 0)
            True
            >>> Real(5) == Complex(5, 12)
            False
            >>> Real(5) == 5.5
            False
        '''
        if type(other) == Complex and other._imag==0 :
            if self._real*1.0 == other._real*1.0:
                return True
        else:
            if type(other) == Real:
                if self._real*1.0 == other._real*1.0:
                    return True
            else:
                return False
    
    def __int__(self):
        self = int(self._real)
        return self
    
    def __float__(self):
        self = float(self._real)
        return self

            
        # YOUR CODE STARTS HERE


def run_tests():
    import doctest
    doctest.testmod(verbose=True)
    
if __name__ == "__main__":
    run_tests()