AES = int(input("AES:"))
Maths = int(input("Maths:"))
Physics = int(input("Physics:"))
Programming = int(input("Programming:"))
GPA = (AES + Maths + Physics + Programming)/4

if AES>100 or Maths>100 or Physics>100 or Programming>100:
    print("Error")
elif AES<0 or Maths<0 or Physics<0 or Programming<0:
    print("Error")
elif GPA>60:
    print("NO PROGRESS")
elif AES<40 or Maths<40 or Physics<40 or Programming<40:
    print("NOT PASS")
else:
    print("GOOD JOB")