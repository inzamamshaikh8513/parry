class student_2:
    name = "Inzamam"
    standard = "8"
    avg_score = "A"
   
    def intro(self):
        print("Hello I am a student")
    def details(self):
        print("My name is", self.name)
        print("I study in", self.standard+"th standard")
        print("My average test score is", self.avg_score)


ob = student_2()
ob.intro
ob.details()        


