class Complex:
    """ Complex number of the form a + bi, where a and b are real numbers, and i is an indeterminate satisfying i**2 = −1 
        >>> a=Complex(5,-6)
        >>> b=Complex(2,14)
        >>> a*b
        94 + 58i
        >>> b*5
        10 + 70i
        >>> 5*b
        10 + 70i
        >>> isinstance(5*b, Complex)
        True
        >>> a.conjugate()
        5 + 6i
        >>> b.conjugate()
        2 - 14i
    """

    def __init__(self,r,i):
        self._real = r
        self._imag = i
    
    def __str__(self):
        """Display Complex number"""
        if self._imag>=0:
           return f"{self._real} + {self._imag}i" 
        else:
           return f"{self._real} - {abs(self._imag)}i"
    def conjugate(self):
        """Returns a Complex object that represents the Complex conjugate"""
        return Complex(self._real,-self._imag)
    __repr__ = __str__
    def __mul__(self,other):
        if isinstance(other, Complex):
            real_part = self._real * other._real - self._imag * other._imag
            imag_part = self._real * other._imag + self._imag * other._real
            ans = Complex(real_part, imag_part)
        else:
            real_part = self._real * other
            imag_part = self._imag * other
            ans = Complex(real_part, imag_part)
        return ans
    def __rmul__(self,other):
        """Multiply a real and Complex number"""
        return self*other        
def run_tests():
    import doctest
    doctest.testmod(verbose=True)
    
if __name__ == "__main__":
    run_tests()