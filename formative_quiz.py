#Intro

def user():
    print ("Please enter your name to begin!")
    name = input("Enter your name here:")
    print("-----------------")
    print(f"Hello {name}! How much do you know about the Bank of England?")
    print("-----------------")
    print("please answer in lowercase")
    print("-----------------")

#Q&A in dictionary

questions = [
    ("What is the value of all banknote denominations totalled?", "85"),
    ("Which Year did the new polymer £5 come into circulation?", "2016"),
    ("Who is currently on the £10 note?", "jane austen"),
    ("What colour is the £20 note?", "purple"),
    ("Which year was the first woman employed by the Bank of England?","1884")
]

#Questions

def ask_question(question):
    answer = input(question + " ")
    return answer

#Answers

def check_answer(input_answer, answer):
    if input_answer == answer:
        print(f"Correct✅The answer is {answer}")
        return True
    else:
        print(f"Incorrect❌ The answer is not {input_answer}, it is {answer}")
        return False

#Run and check answers

def run_quiz():
    name = user()

    for question, correct_answer in questions:
        user_answer = ask_question(question)
        check_answer(user_answer, correct_answer)

run_quiz()

print(f"Thanks for playing🙂")