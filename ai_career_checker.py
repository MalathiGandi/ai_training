a=input()
b=int(input())
python_skill=int(input())
dsa_skill=int(input())
ml_skill=int(input())
projects_completed=int(input())

overall_score=(python_skill*0.4 + dsa_skill*0.3 + ml_skill*0.2 + projects_completed*0.1)
print("Overall Score:", overall_score)
if overall_score>=8:
    print("status:good")
elif overall_score>=6:
    print("status:average")
elif overall_score>=4:
    print("status:keep building fundamentals.")
else:
    print("bad")
print("Next Priority: python / ML")