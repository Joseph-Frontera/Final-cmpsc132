n = 50
s = Stack()
out=[]
while (n > 0):
   s.push(n % 2)
   n //= 2

while not s.isEmpty():
   out.append(str(s.pop()))

print(''.join(out))
