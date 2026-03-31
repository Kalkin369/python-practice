class Students:
    def __init__(self):
     self.name=input("Enter your name:")
     self.roll_no=int(input("Enter your roll no:"))
     self.Class=input("Enter your class :")
    def student_mark(self):
       self.eng=int(input("enter your eng mark:"))
       self.math=int(input("Enter your math mark:"))
       self.bio=int(input("Enter your bio mark:"))
       self.chem=int(input("enter your chem mark:"))
    def display_details(self):
       print(self.name)
       print(self.roll_no)
       print(self.Class)
       print(f'total mark is {self.eng + self.math + self.bio + self.chem}')
       
       
       
       
          
a=Students()
a.student_mark()
a.display_details()     

    
    
   

    