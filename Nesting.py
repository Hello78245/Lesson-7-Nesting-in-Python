medical_cause=input("did you have a medical cause, yes or no:")
atten=int(input("Enter the attendence of the student/person/subject:"))
if medical_cause=='yes': #checking the condition 1
    print("You are Allowed")
else:
    if atten>=75: #checking the condition 2
        print("Allowed")
    else:
        print("Not Allowed")