class Question:
    def __init__(self,text,options,correct_answer):
        self.text=text
        self.options=options
        self.correct_answer=correct_answer
    def is_correct(self,answer):
        return answer.lower()==self.correct_answer.lower()
def ask_question(question, q_no):
    print(f"\nQ{q_no}. {question.text}")
    for idx, opt in enumerate(question.options, start=1):
        print(f"  {idx}. {opt}")
    while True:
        user_input = input("Enter option number: ").strip()
        try:
            idx = int(user_input)
            if 1 <= idx <= len(question.options):
                chosen = question.options[idx - 1]
                if question.is_correct(chosen):
                    print("Correct! ✅")
                    return True
                else:
                    print(f"Wrong ❌. Correct answer: {question.correct_answer}")
                    return False
            else:
                print(f"Please enter a number between 1 and {len(question.options)}.")
        except ValueError:
            print("Invalid input. Enter a number only.")
def start_Quiz(questions):
    print("\nstart your quiz! ")
    score=0
    for i,q in enumerate(questions,start=1):
        if ask_question(q,i):
            score=score+1
    print("\n quiz completed ✅")
    print(f"your score:{score}/{len(questions)}")
def main():
    q1 = Question("What is the capital of India?",["Mumbai", "Delhi", "Kolkata", "Chennai"], "Delhi")
    q2 = Question("Which language is known as the 'mother of all languages'?",["C", "Python", "Java", "Assembly"], "C")
    q3 = Question("Who developed Python?",["Guido van Rossum", "James Gosling", "Dennis Ritchie", "Bjarne Stroustrup"],"Guido van Rossum")
    questions=[q1,q2,q3]
    start_Quiz(questions)
main()