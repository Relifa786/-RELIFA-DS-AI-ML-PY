#Student Grade Calculator
name=input("Enter Student Name:")
marks=float(input("Enter marks out of 100:"))
if marks >= 90:
   Grade = "A+"
elif marks>=75:
    Grade="A"
elif marks>=60:
     Grade="B"
elif marks>=50:
      Grade="C"
else:
     Grade="Fail"
print(f"Student:{name}")
print(f"Marks:{marks}")
print(f"Grade:{Grade}")