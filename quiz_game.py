print("WELCOME TO MY COMPUTER QUIZ")
playing = input("do yo want to play?")

questions = (("how many element in PT table"),
             ("hotest gas in atmosphere"),
             ("colour of earth"))


options = (("A.112","B.118","C.114"),
           ("A.OXYGEN","B.NITROGEN","C.HILIUM"),
           ("A.blue","B.pink","C.red"))

answer = ("B","A","A")
guesses = []
score =0
question_num = 0
for question in questions:
    print("---------------------------")
    print(question)
for option in options[question_num]:
    print(option)

    guess = input("enter your guess:")
    question_num = question_num + 1