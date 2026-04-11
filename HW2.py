import random, os
class Course:
    
    def __init__(self, cid, cname, credits):
        self.cid = cid
        self.cname  = cname
        self.credits = credits
    def __str__(self):
        return f"{self.cid}({self.credits}): {self.cname}"
        pass
    __repr__ = __str__
    def __eq__(self, other):
        if type(other)== Course:
            if self.cid == other.cid:
                return True
            else:
                return False
        else:
            return False
        pass

    #doctest.run_docstring_examples(by_department, globals(), name='HW1',verbose=True)
class Catalog:
    '''
    >>> C = Catalog()
    >>> C.courseOfferings
    {}
    >>> C._loadCatalog("cmpsc_catalog_small.csv")
    >>> C.courseOfferings
    {'CMPSC 132': CMPSC 132(3): Programming and Computation II, 'MATH 230': MATH 230(4): Calculus and Vector Analysis, 'PHYS 213': PHYS 213(2): General Physics, 'CMPEN 270': CMPEN 270(4): Digital Design, 'CMPSC 311': CMPSC 311(3): Introduction to Systems Programming, 'CMPSC 360': CMPSC 360(3): Discrete Mathematics for Computer Science}
    >>> C.removeCourse('CMPSC 360')
    'Course removed successfully'
    >>> C.courseOfferings
    {'CMPSC 132': CMPSC 132(3): Programming and Computation II, 'MATH 230': MATH 230(4): Calculus and Vector Analysis, 'PHYS 213': PHYS 213(2): General Physics, 'CMPEN 270': CMPEN 270(4): Digital Design, 'CMPSC 311': CMPSC 311(3): Introduction to Systems Programming}
    >>> isinstance(C.courseOfferings['CMPSC 132'], Course)
    True
    '''
    def __init__(self):
        self.courseOfferings= {}
        pass
    def addCourse(self, cid, cname, credits):
        if cid not in self.courseOfferings:
            self.courseOfferings[cid] = Course(cid, cname, credits)
            return "Course added successfully"
        else:
            return "Course already added"
                
    # YOUR CODE STARTS HERE
        pass
    def removeCourse(self, cid):
        if cid in self.courseOfferings:
            del self.courseOfferings[cid]
            return "Course removed successfully"
        else:
            return "Course not found"

    # YOUR CODE STARTS HERE
        pass
    def _loadCatalog(self, file):
        target_path = os.path.join(os.path.dirname(__file__), file)
        with open(target_path, "r") as f:
            course_info = f.readlines()
        lst = []
        for line in course_info:
            line_clean = line.strip("\n")
            lst = line_clean.split(",")
            self.addCourse(lst[0], lst[1], int(lst[2]))

            
class Semester:
    '''
    >>> cmpsc131 = Course('CMPSC 131', 'Programming in Python I', 3)
    >>> cmpsc132 = Course('CMPSC 132', 'Programming in Python II', 3)
    >>> math230 = Course("MATH 230", 'Calculus', 4)
    >>> phys213 = Course("PHYS 213", 'General Physics', 2)
    >>> econ102 = Course("ECON 102", 'Intro to Economics', 3)
    >>> phil119 = Course("PHIL 119", 'Ethical Leadership', 3)
    >>> spr22 = Semester()
    >>> spr22
    No courses
    >>> spr22.addCourse(cmpsc132)
    >>> isinstance(spr22.courses['CMPSC 132'], Course)
    True
    >>> spr22.addCourse(math230)
    >>> spr22
    CMPSC 132; MATH 230
    >>> spr22.isFullTime
    False
    >>> spr22.totalCredits
    7
    >>> spr22.addCourse(phys213)
    >>> spr22.addCourse(econ102)
    >>> spr22.addCourse(econ102)
    'Course already added'
    >>> spr22.addCourse(phil119)
    >>> spr22.isFullTime
    True
    >>> spr22.dropCourse(phil119)
    >>> spr22.addCourse(Course("JAPNS 001", 'Japanese I', 4))
    >>> spr22.totalCredits
    16
    >>> spr22.dropCourse(cmpsc131)
    'No such course'
    >>> spr22.courses
    {'CMPSC 132': CMPSC 132(3): Programming in Python II, 'MATH 230': MATH 230(4): Calculus, 'PHYS 213': PHYS 213(2): General Physics, 'ECON 102': ECON 102(3): Intro to Economics, 'JAPNS 001': JAPNS 001(4): Japanese I}'''
    def __init__(self):
        self.courses = {}
        pass
    def __str__(self):
        if self.courses == {}:
            return "No courses"
        else:
            return "; ".join(self.courses.keys())
    # YOUR CODE STARTS HERE
        pass
    __repr__ = __str__
    def addCourse(self, course):
        if course.cid in self.courses:
            return "Course already added"
        else:
            self.courses[course.cid] = course
        pass
    def dropCourse(self, course):
        if course.cid not in self.courses:
            return "No such course"
        else:
            del self.courses[course.cid]
        pass
    @property
    def totalCredits(self):
        total = 0
        for course in self.courses.values():
            total += course.credits
        return total
        pass
    @property
    def isFullTime(self):
        if self.totalCredits >= 12:
            return True
        else:
            return False
class Loan:
    '''
    >>> import random
    >>> random.seed(2) # Setting seed to a fixed value, so you can predict what numbers the random module will generate
    >>> first_loan = Loan(4000)
    >>> first_loan
    Balance: $4000
    >>> first_loan.loan_id
    17412
    >>> second_loan = Loan(6000)
    >>> second_loan.amount
    6000
    >>> second_loan.loan_id
    22004
    >>> third_loan = Loan(1000)
    >>> third_loan.loan_id
    21124
    '''
    def __init__(self, amount):
        self.amount = amount
        self.loan_id = self.__getloanID
        # YOUR CODE STARTS HERE
        pass
    def __str__(self):
        # YOUR CODE STARTS HERE
        return f"Balance: ${self.amount}"
        pass
    __repr__ = __str__
    @property
    def __getloanID(self):
        return random.randint(10000,99999)
    # YOUR CODE STARTS HERE
        pass
class StudentAccount:
    '''
    >>> C = Catalog()
    >>> C._loadCatalog("cmpsc_catalog_small.csv")
    >>> s1 = Student('Jason Lee', '204-99-2890', 'Freshman')
    >>> s1.registerSemester()
    >>> s1.enrollCourse('CMPSC 132', C)
    'Course added successfully'
    >>> s1.account.balance
    3000
    >>> s1.enrollCourse('CMPSC 360', C)
    'Course added successfully'
    >>> s1.account.balance
    6000
    >>> s1.enrollCourse('MATH 230', C)
    'Course added successfully'
    >>> s1.enrollCourse('PHYS 213', C)
    'Course added successfully'
    >>> print(s1.account)
    Name: Jason Lee
    ID: jl2890
    Balance: $12000
    >>> s1.account.chargeAccount(100)
    12100
    >>> s1.account.balance
    12100
    >>> s1.account.makePayment(200)
    11900
    >>> s1.getLoan(4000)
    >>> s1.account.balance
    7900
    >>> s1.getLoan(8000)
    >>> s1.account.balance
    -100
    >>> s1.enrollCourse('CMPEN 270', C)
    'Course added successfully'
    >>> s1.account.balance
    3900
    >>> s1.dropCourse('CMPEN 270')
    'Course dropped successfully'
    >>> s1.account.balance
    1900.0
    >>> s1.account.loans
    {27611: Balance: $4000, 84606: Balance: $8000}
    >>> StudentAccount.CREDIT_PRICE = 1500
    >>> s2 = Student('Thomas Wang', '123-45-6789', 'Freshman')
    >>> s2.registerSemester()
    >>> s2.enrollCourse('CMPSC 132', C)
    'Course added successfully'
    >>> s2.account.balance
    4500
    >>> s1.enrollCourse('CMPEN 270', C)
    'Course added successfully'
    >>> s1.account.balance
    7900.0
    '''
    CREDIT_PRICE = 1000
    def __init__(self, student):
    # YOUR CODE STARTS HERE
        self.student = student
        self.balance = 0
        self.loans = {}
        pass
    def __str__(self):
        return f"Name: {self.student.name}\nID: {self.student.id}\nBalance: ${self.balance}"
    __repr__ = __str__
    def makePayment(self, amount):
        self.balance -= amount
        return self.balance
    def chargeAccount(self, amount):
        self.balance += amount
        return self.balance

class Person:
    '''

    >>> p1 = Person('Jason Lee', '204-99-2890')
    >>> p2 = Person('Karen Lee', '247-01-2670')
    >>> p1
    Person(Jason Lee, ***-**-2890)
    >>> p2
    Person(Karen Lee, ***-**-2670)
    >>> p3 = Person('Karen Smith', '247-01-2670')
    >>> p3
    Person(Karen Smith, ***-**-2670)
    >>> p2 == p3
    True
    >>> p1 == p2
    False
    '''
    def __init__(self, name, ssn):
# YOUR CODE STARTS HERE
        self.name = name
        self.ssn = ssn
        pass
    def __str__(self):
        return f"Person({self.name}, ***-**-{self.ssn[-4:]})"
    __repr__ = __str__
    def get_ssn(self):
        return self.ssn
    # YOUR CODE STARTS HERE
        pass
    def __eq__(self, other):
        if type(other) == Person:
            if self.ssn == other.ssn:
                return True
        return False

        pass
class Staff(Person):
    '''
    >>> C = Catalog()
    >>> C._loadCatalog("cmpsc_catalog_small.csv")
    >>> s1 = Staff('Jane Doe', '214-49-2890')
    >>> s1.getSupervisor
    >>> s2 = Staff('John Doe', '614-49-6590', s1)
    >>> s2.getSupervisor
    Staff(Jane Doe, 905jd2890)
    >>> s1 == s2
    False
    >>> s2.id
    '905jd6590'
    >>> p = Person('Jason Smith', '221-11-2629')
    >>> st1 = s1.createStudent(p)
    >>> isinstance(st1, Student)
    True
    >>> s2.applyHold(st1)
    'Completed!'
    >>> st1.registerSemester()
    'Unsuccessful operation'
    >>> s2.removeHold(st1)
    'Completed!'
    >>> st1.registerSemester()
    >>> st1.enrollCourse('CMPSC 132', C)
    'Course added successfully'
    >>> st1.semesters
    {1: CMPSC 132}
    >>> s1.applyHold(st1)
    'Completed!'
    >>> st1.enrollCourse('CMPSC 360', C)
    'Unsuccessful operation'
    >>> st1.semesters
    {1: CMPSC 132}
    '''
    def __init__(self, name, ssn, supervisor=None):
    # YOUR CODE STARTS HERE
        super().__init__(name,ssn)
        self.__supervisor = supervisor
        pass
    def __str__(self):
        return f"Staff({self.name}, {self.id})"
        # YOUR CODE STARTS HERE
        pass
    __repr__ = __str__
    @property
    def id(self):
        name_lst = self.name.split()
        initials = ""
        for name in name_lst:
            first_letter = name[0].lower()
            initials += first_letter
        last_four = self.get_ssn()[-4:]
        return f"905{initials}{last_four}"

    # YOUR CODE STARTS HERE
        pass
    @property
    def getSupervisor(self):
        return self.__supervisor
    # YOUR CODE STARTS HERE
        pass
    def setSupervisor(self, new_supervisor):
        if type(new_supervisor) == Staff:
            self.__supervisor = new_supervisor
            return 'Completed!'
        pass
    def applyHold(self, student):
        if isinstance(student, Student):
            student.hold = True
            return 'Completed!'
        
        pass
    def removeHold(self, student):
        if isinstance(student, Student):
            student.hold = False
            return 'Completed!'
    # YOUR CODE STARTS HERE
        pass
    def unenrollStudent(self, student):
        if isinstance(student, Student):
            student.active = False
            return 'Completed!'
    # YOUR CODE STARTS HERE
        pass
    def createStudent(self, person):
        return Student(person.name, person.get_ssn(), "Freshman")
    # YOUR CODE STARTS HERE
        pass
class Student(Person):
    '''
    >>> C = Catalog()
    >>> C._loadCatalog("cmpsc_catalog_small.csv")
    >>> s1 = Student('Jason Lee', '204-99-2890', 'Freshman')
    >>> s1
    Student(Jason Lee, jl2890, Freshman)
    >>> s2 = Student('Karen Lee', '247-01-2670', 'Freshman')
    >>> s2
    Student(Karen Lee, kl2670, Freshman)
    >>> s1 == s2
    False
    >>> s1.id
    'jl2890'
    >>> s2.id
    'kl2670'
    >>> s1.registerSemester()
    >>> s1.enrollCourse('CMPSC 132', C)
    'Course added successfully'
    >>> s1.semesters
    {1: CMPSC 132}
    >>> s1.enrollCourse('CMPSC 360', C)
    'Course added successfully'
    >>> s1.enrollCourse('CMPSC 465', C)
    'Course not found'
    >>> s1.semesters
    {1: CMPSC 132; CMPSC 360}
    >>> s2.semesters
    {}
    >>> s1.enrollCourse('CMPSC 132', C)
    'Course already enrolled'
    >>> s1.dropCourse('CMPSC 360')
    'Course dropped successfully'
    >>> s1.dropCourse('CMPSC 360')
    'Course not found'
    >>> s1.semesters
    {1: CMPSC 132}
    >>> s1.registerSemester()
    >>> s1.semesters
    {1: CMPSC 132, 2: No courses}
    >>> s1.enrollCourse('CMPSC 360', C)
    'Course added successfully'
    >>> s1.semesters
    {1: CMPSC 132, 2: CMPSC 360}
    >>> s1.registerSemester()
    >>> s1.semesters
    {1: CMPSC 132, 2: CMPSC 360, 3: No courses}
    >>> s1
    Student(Jason Lee, jl2890, Sophomore)
    >>> s1.classCode
    'Sophomore'
    '''
    def __init__(self, name, ssn, year):
        random.seed(1)
        super().__init__(name,ssn)
        self.classCode = year
        self.semesters = {}
        self.hold = False
        self.active = True
        self.account = self.__createStudentAccount()

        # YOUR CODE STARTS HERE
    def __str__(self):
        return f"Student({self.name}, {self.id}, {self.classCode})"
        pass
    __repr__ = __str__
    def __createStudentAccount(self):
        if self.active:
            return StudentAccount(self)
        pass
    @property
    def id(self):
        name_lst = self.name.split()
        initials = ""
        for name in name_lst:
            first_letter = name[0].lower()
            initials += first_letter
        last_four = self.get_ssn()[-4:]
        return f"{initials}{last_four}"
        pass
    def registerSemester(self):
        if not self.active or self.hold:
            return "Unsuccessful operation"

        next_key = max(self.semesters.keys(), default=0) + 1
        self.semesters[next_key] = Semester()

        if next_key <= 2:
            self.classCode = "Freshman"
        elif next_key <= 4:
            self.classCode = "Sophomore"
        elif next_key <= 6:
            self.classCode = "Junior"
        else:
            self.classCode = "Senior"
    def enrollCourse(self, cid, catalog):
        if not self.active or self.hold:
            return "Unsuccessful operation"

        if not self.semesters:
            return "Unsuccessful operation"

        if cid not in catalog.courseOfferings:
            return "Course not found"

        current_sem = self.semesters[max(self.semesters.keys())]

        if cid in current_sem.courses:
            return "Course already enrolled"

        course = catalog.courseOfferings[cid]
        current_sem.addCourse(course)

        cost = course.credits * StudentAccount.CREDIT_PRICE
        self.account.chargeAccount(cost)

        return "Course added successfully"
    # YOUR CODE STARTS HERE
        pass
    def dropCourse(self, cid):
        if not self.active or self.hold:
            return "Unsuccessful operation"

        if not self.semesters:
            return "Course not found"

        current_sem = self.semesters[max(self.semesters.keys())]

        if cid not in current_sem.courses:
            return "Course not found"

        course = current_sem.courses[cid]
        current_sem.dropCourse(course)

        refund = (course.credits * StudentAccount.CREDIT_PRICE) / 2
        self.account.makePayment(refund)
        return "Course dropped successfully"
    # YOUR CODE STARTS HERE
        pass
    def getLoan(self, amount):
        loan = Loan(amount)
        self.account.loans[loan.loan_id] = loan
        self.account.makePayment(amount)
        pass
    
# Run tests per function - Uncomment the next line to run doctest by function.
def run_tests():
    import doctest
    doctest.testmod(verbose=True) 
    
    
    
if __name__ == "__main__":
    run_tests()