# lab 7 - exercise 5

def get_info():
    name = input("enter your name: ")
    score = get_overall_score()
    print("Overall score of {0} is {1:<.2f}\n".format(name,score))
    return ( score, name )

def get_overall_score():
    return get_exam_score() + get_GPA_score()

def get_exam_score():
    if have_SAT_score():
        return get_SAT_score()
    else:
        return get_ACT_score()

def have_SAT_score():
    choice = ''
    while choice not in [ 'sat', 'act' ]:
        choice = input("do you have SAT or ACT score (enter 'sat' or 'act')? ").strip().lower()
    return choice == 'sat'

def get_SAT_score():
    print("Your SAT score:")
    math = read_int("math: ",200,800)
    reading = read_int("reading: ",200,800)
    writing = read_int("writing: ",200,800)
    return SAT_score(math,reading,writing)

def get_ACT_score():
    print("Your ACT score:")
    english = read_int("english: ",1,36)
    math = read_int("math: ",1,36)
    reading = read_int("reading: ",1,36)
    science = read_int("science: ",1,36)
    return ACT_score(english,math,reading,science)

def get_GPA_score():
    print("Your GPA score")
    actual = read_float("actual: ",1.0,4.0)
    transcript = read_float("transcript: ",0.0,1.0)
    return GPA_score(actual,transcript)

def read_int(prompt,a,b):
    x = a - 1
    while x < a or x > b:
        x = int(input(prompt))
    return x

def read_float(prompt,a,b):
    x = a - 1
    while x < a or x > b:
        x = float(input(prompt))
    return x

def SAT_score(math,reading,writing):
    return (2*math + reading + writing)/32

def ACT_score(english,math,reading,science):
    return (2*math + english + reading + science)/1.8

def GPA_score(actual,transcript):
    return actual * transcript * 25

def more_student():
    answer = "x"
    while answer not in [ "", "y" ]:
        answer = input("enter 'y' to add one more student or just press <ENTER> to quit: ").strip().lower()
    return answer == "y"

# main program

students = []

while more_student():
    students.append(get_info())

print()
students.sort()
students.reverse()

for s in students:
    print("{0:>20s} {1:>6.2f}".format(s[1],s[0]))

    
