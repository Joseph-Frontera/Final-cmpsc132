def get_path(file_name):
    """
    Returns a string with the absolute path of a given file_name located in the
    same directory as this script
    # Do not modify this function in any way
    >>> get_path('words.txt') # HW1.py and words.txt located in HW1 folder
    'G:\My Drive\CMPSC132\HW1\words.txt'
    """
    import os
    target_path = os.path.join(os.path.dirname(__file__), file_name)
    return target_path

def rectangle(perimeter,area):
    """

    >>> rectangle(14, 10)
    5
    >>> rectangle(12, 5)
    5
    >>> rectangle(25, 25)
    False
    >>> rectangle(50, 100)
    20
    >>> rectangle(11, 5)
    False
    >>> rectangle(11, 4)
    False
    """
    import math

    for i in range(1,area):
        test_factor = area//i
        if((test_factor * 2) + (i*2))== perimeter and (i * test_factor) == area:
            if test_factor > i:
                return test_factor
            else:
                return i
    return False


#- YOUR CODE STARTS HERE
    pass
def to_decimal(oct_num):
    """
    >>> to_decimal(237)
    159
    >>> to_decimal(35)
    29
    >>> to_decimal(600)
    384
    >>> to_decimal(420)
    272
    """
    pow = 0
    total = 0
    while oct_num >0:
        total += oct_num % 10 * (8 ** pow)
        oct_num = oct_num //10
        pow += 1
    return total
def has_hoagie(num):
    """
    >>> has_hoagie(737)
    True
    >>> has_hoagie(35)
    False
    >>> has_hoagie(-6060)
    True
    >>> has_hoagie(-111)
    True
    >>> has_hoagie(6945)
    False
    """
    if num < 0:
        num = num *-1
    while num > 0:
        if num % 10 == (num//100) %10:
            return True
        num = num//10
    return False

#- YOUR CODE STARTS HERE
def is_identical(num_1, num_2):
    """
    >>> is_identical(51111315, 51315)
    True
    >>> is_identical(7006600, 7706000)
    True
    >>> is_identical(135, 765)
    False
    >>> is_identical(2023, 20)
    False
    """
  
    num_1_final = 0
    num_2_final = 0
    count = 1
    count_2 = 1
    while num_1> 0:
        if num_1%10 == (num_1//10)%10:
            num_1 = num_1//10
        else:
            num_1_final += (num_1%10) * count
            count *= 10
            num_1 = num_1//10
    while num_2> 0:
        if num_2%10 == (num_2//10)%10:
            num_2 = num_2//10
        else:
            num_2_final += (num_2%10) *count_2
            count_2 *= 10
            num_2 = num_2//10
        

    while (num_1_final or num_2_final) != 0:
        
        if (num_1_final%10) !=(num_2_final%10):
            return False
        num_1_final = num_1_final//10
        num_2_final = num_2_final//10
    return True
        

def hailstone(num):
    """
    >>> hailstone(10)
    [10, 5, 16, 8, 4, 2, 1]
    >>> hailstone(1)
    [1]
    >>> hailstone(27)
    [27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91, 274, 137, 412, 206, 103, 310, 155, 466, 233, 700, 350, 175, 526, 263, 790, 395, 1186, 593, 1780, 890, 445, 1336, 668, 334, 167, 502, 251, 754, 377, 1132, 566, 283, 850, 425, 1276, 638, 319, 958, 479, 1438, 719, 2158, 1079, 3238, 1619, 4858, 2429, 7288, 3644, 1822, 911, 2734, 1367, 4102, 2051, 6154, 3077, 9232, 4616, 2308, 1154, 577, 1732, 866, 433, 1300, 650, 325, 976, 488, 244, 122, 61, 184, 92, 46, 23, 70, 35, 106, 53, 160, 80, 40, 20, 10, 5, 16, 8, 4, 2, 1]
    >>> hailstone(7)
    [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
    >>> hailstone(19)
    [19, 58, 29, 88, 44, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
    """
    stone = []
    while num != 1:
        if num %  2 == 0:
            stone.append(num)
            num = num//2
            
        else:
            stone.append(num)
            num = 3 * num + 1
    stone.append(num)
    return stone

def overloaded_add(d, key, value):
    """
    Adds the key value pair to the dictionary. If the key is already in the
    dictionary, the value is made a list and the new value is appended to it.
    >>> d = {"Alice": "Engineer"}
    >>> overloaded_add(d, "Bob", "Manager")
    >>> overloaded_add(d, "Alice", "Sales")
    >>> d == {"Alice": ["Engineer", "Sales"], "Bob": "Manager"}
    True
    """
    lst = []
    if key not in d:
        d[key] = value
    else:
        lst.append(d[key])
        lst.append(value)
        d[key] = lst

        
def by_department(d):
    """
    >>> employees = {
    ... 1: {'name': 'John Doe', 'position': 'Manager', 'department': 'Sales'},
    ... 2: {'position': 'Budget Advisor', 'name': 'Sara Miller', 'department': 'Finance'},
    ... 3: {'name': 'Jane Smith', 'position': 'Engineer', 'department': 'Engineering'},
    ... 4: {'name': 'Bob Johnson', 'department': 'Finance', 'position': 'Analyst'},
    ... 5: {'position': 'Senior Developer', 'department': 'Engineering', 'name': 'Clark Wayne'}
    ... }
    >>> by_department(employees)
    {'Sales': [{'emp_id': 1, 'name': 'John Doe', 'position': 'Manager'}], 'Finance': [{'emp_id': 2, 'name': 'Sara Miller', 'position': 'Budget Advisor'}, {'emp_id': 4, 'name': 'Bob Johnson', 'position': 'Analyst'}], 'Engineering': [{'emp_id': 3, 'name': 'Jane Smith', 'position': 'Engineer'}, {'emp_id': 5, 'name': 'Clark Wayne', 'position': 'Senior Developer'}]}
    """
    dict={}
    inner = {}
    lst = []
    for key in d:
        dept_name = d[key]['department']
        inner["emp_id"] = key
        inner['name'] = d[key]['name']
        inner['position']= d[key]['position']
        lst.append(inner)
        if dept_name not in dict:
            dict[dept_name] = lst
        else:
            dict[dept_name] += lst
        inner = {}
        lst= []
    return dict
def successors(file_name):
    """
    >>> expected = {'.': ['We', 'Maybe'], 'We': ['came'], 'came': ['to'], 'to': ['learn', 'have', 'make'], 'learn': [',', 'how'], ',': ['eat'], 'eat': ['some'], 'some': ['pizza'], 'pizza': ['and', 'too'], 'and': ['to'], 'have': ['fun'], 'fun': ['.'], 'Maybe': ['to'], 'how': ['to'], 'make': ['pizza'], 'too': ['!']}
    >>> returnedDict = successors('items.txt')
    >>> expected == returnedDict
    True
    >>> returnedDict['.']
    ['We', 'Maybe']
    >>> returnedDict['to']
    ['learn', 'have', 'make']
    >>> returnedDict['fun']
    ['.']
    >>> returnedDict[',']
    ['eat']
    """
    d={}
    lst_inner = []
    file_path = get_path(file_name)
    with open(file_path, 'r') as file:
        contents = file.read()
        contents = "." +contents
        temp= ""
    for char in contents:
        if char.isalnum() ==False:
            temp += " " + char + " " 
        else:
           temp += char
    lst = temp.split()
    
    for i in range(len(lst)):
        if i + 1 < len(lst):
            if lst[i]  in d:
                lst_inner = d[lst[i]]
            lst_inner.append(lst[i+1])
            d[lst[i]]= lst_inner
        else:
            if lst[i]  in d:
                lst_inner = d[lst[i]]
            
        lst_inner = []
    dupe_list = []
    for key in d:
        for i in range(len(d[key])):
            if d[key][i] not in dupe_list:
                dupe_list.append(d[key][i])
        d[key] = dupe_list
        dupe_list = []
    return d
############################################################
def addToTrie(trie, word):
    """
The following dictionary represents the trie of the words "A", "I", "Apple":
{'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}}}
>>> trie_dict = {'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}}
>>> addToTrie(trie_dict, 'art')
>>> trie_dict
{'a': {'word': True, 'p': {'p': {'l': {'e': {'word': True}}}}, 'i': {'word': True}, 'r': {'t': {'word': True}}}}
>>> addToTrie(trie_dict, 'moon')
>>> trie_dict
{'a': {'word': True, 'p': {'p': {'l': {'e': {'word': True}}}}, 'i': {'word': True}, 'r': {'t': {'word': True}}}, 'm': {'o': {'o': {'n': {'word': True}}}}}
"""
    current = trie
    for char in word:
        if char not in current:
            current[char] = {}
        current = current[char]
    current['word'] = True
    pass

#- YOUR CODE STARTS HERE
pass
def createDictionaryTrie(file_name):
    """
    >>> trie = createDictionaryTrie("words.txt")
    >>> trie == {'b': {'a': {'l': {'l': {'word': True}}, 't': {'s': {'word': True}}}, 'i': {'r': {'d': {'word': True}},\'n': {'word': True}}, 'o': {'y': {'word': True}}}, 't': {'o': {'y': {'s': {'word': True}}},\'r': {'e': {'a': {'t': {'word': True}}, 'e': {'word':True}}}}}
    True
    """
    d = {}
    with open(file_name, 'r') as file:
        words = file.read()
        words = words.split()
        for element in words:
            clean_word = element.lower()
            addToTrie(d, clean_word)
    return d
    pass

        
def wordExists(trie, word):
    """
    >>> trie_dict = {'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}}
    >>> wordExists(trie_dict, 'armor')
    False
    >>> wordExists(trie_dict, 'apple')
    True
    >>> wordExists(trie_dict, 'apples')
    False
    >>> wordExists(trie_dict, 'a')
    True
    >>> wordExists(trie_dict, 'as')
    False
    >>> wordExists(trie_dict, 'tt')
    False
    """
    current = trie
    for char in word:
        if char not in current:
            return False
        current = current[char]
    return current.get('word', False)
    pass

    


                    
                

            
        
    pass

def run_tests():
    import doctest
    print(createDictionaryTrie("words.txt"))
    doctest.testmod(verbose=True)
    #doctest.run_docstring_examples(by_department, globals(), name='HW1',verbose=True)
   
   
    
# Run tests per function - Uncomment the next line to run doctest by function.
    
if __name__ == "__main__":
    run_tests()
