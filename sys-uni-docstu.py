import sys
class person:
    def __init__(self, name,NID,phone,program,faculty="commerce",semester="frist semester",
year=2026):
        self.name = name
        self.__NID = NID
        self.phone = phone
        self.__faculty = faculty
        self.program = program
        self.__semester = semester
        self.__year = year
    def get_year(self):
        return self.__year
    def set_nid(self,new_NID):
        self.__NID = new_NID
    def get_NID(self):
        return f"your NID is : {self.__NID} "
    def get_fac(self):
        return f'{self.__faculty} faculty'





class doctor(person):
    def __init__(self,name,NID,phone,program,doctorcode,course,salary,faculty="commerce",hoursworked=0,year=2026,semester="frist semester"):
        self.doctorcode = doctorcode
        self.course = course
        self.salary = salary
        self.hoursworked = hoursworked
        super().__init__(name,NID,phone,faculty,program,semester,year)
    def acc_details(self):
        print(f"******** ACC Details for doctors **********\n")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"year: {self.get_year()}")
        print(f"Course: {self.course}")
        print(f"Salary: {self.salary}")
        print(self.get_fac())

    def check_course(self):
        print(f"{self.course} course")
    def change_course(self,new_course):
        self.course = new_course
        print(f"Changed course to {self.course}")

    def add_hoursworked(self,hours):
        self.hoursworked += hours
    def check_hoursworked(self):
        print(f"{self.hoursworked} hours worked")



    def check_salary(self):
        if self.hoursworked > 30:
            overtime = self.hoursworked - 30
            extra=overtime * (self.salary / 30)
            print(f"Overtime: {extra}\n")
            print(f"salary after overtime: {self.salary+extra}")
        else:
            print(f"salary: {self.salary}\n")

    def operation_trans_doc(self):
        print("1. Doctor Account Details ")
        print("2. Check Course  ")
        print("3. Change Course")
        print("4. Check Hours worked")
        print("5. Check Salary ")
        print("6. Add hours worked")
        print("7. Exit")
        while True:
            try:
                option = int(input("Enter your choice:1,2,3,4,,5,6,7 "))
            except:
                print("Please enter a num only")
                continue
            else:
                if option == 1:
                    self.acc_details()
                elif option == 2:
                    self.check_course()
                elif option == 3:
                    new_course=input("pls enter your new course ")
                    self.change_course(new_course)
                elif option == 4:
                    self.check_hoursworked()
                elif option == 5:
                    self.check_salary()
                elif option == 6:
                    hours=int(input("Enter your hours worked: "))
                    self.add_hoursworked(hours)
                elif option == 7:
                    print("thx for using our sys")
                    sys.exit()
                else:
                    print("Please enter a valid option")



class student(person):
    def __init__(self,name,NID,phone,SID,university,program,faculty="commerce",semester="first",year=2026):
        self.SID = SID
        self.university = university
        super().__init__(name,NID,phone,program,faculty,semester,year)
    def acc_details(self):
        print(f"********ACC Details STU**********\n")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"SID: {self.SID}")
        print(f"University: {self.university}")
        print(f"Program: {self.program}")
    def check_nid(self):
        print(self.get_NID())
    def operation_trans_student(self):
        print("""
        1. Student Account Details 
        2. Check National ID (NID) 
        3. Change National ID (NID) 
        4. Exit  \n""")
        while True:
            try:
                opti=int(input("  enter your choice 1,2,3,4: \n"))
            except:
                print("Please enter a num only")
                continue
            else:
                if opti == 1:
                    self.acc_details()
                elif opti == 2:
                    self.check_nid()
                elif opti == 3:
                    n_nid=int(input("enter your new NID: "))
                    self.set_nid(n_nid)
                elif opti == 4:
                    print("thx for using our sys")
                    sys.exit()
                else:
                    print("Please enter a valid option")



print("*******WELCOME TO OUR SYSTEM*******")
print("____________________________________________\n")
print("----------ACCOUNT CREATION----------")
name = input("Enter your name: ")
nid = int(input("Enter your NID: "))
phone = input("Enter your Phone: ")
program = input("Enter your program code: ")
p1=person(name,nid,phone,program)
print("pls choose which account you want:\n")

print("1: doctor")
print("2: student")
while True :
    try:
        choice = int(input("Enter your choice 1 , 2: "))
    except:
        print("Please enter a number")
        continue

    if choice == 1:
        print("complete doctor registration")
        doctorcode=int(input("Enter your doctor code: "))
        course=input("Enter your course code: ")
        salary=int(input("Enter your salary: "))
        faculty="commerce"
        d1 = doctor(name, nid, phone, faculty, doctorcode, course, salary)
        # d1.operation_trans_doc()
        pp=int(input("you want any other action? 1: yes 2: no\n"))
        if pp == 1:
            d1.operation_trans_doc()

        elif pp == 2:
            break
        else:
            print("wrong choice")




    elif choice == 2:
        print("complete student registration")
        sid=int(input("Enter your student code: "))
        university=input("Enter your university: ")
        program = input("Enter your program name: ")
        s1=student(name,nid,phone,sid,university,program)
        # s1.operation_trans_student()
        o=int(input("you want any other action? 1: yes 2: no\n"))
        if o == 1:
            s1.operation_trans_student()
        elif o == 2:
            break
        else:
            print("wrong choice")

    else:
        print("wrong choice")




