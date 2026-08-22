from question_model import Question
from data import question_data
from quiz_brain import QuizBrain


question_bank = []

for i in question_data:
    q_text = i["text"]
    q_answer = i["answer"]
    #cerater a new object
    new_q = Question(q_text ,q_answer)
    question_bank.append(new_q)

Quiz = QuizBrain(question_bank)

while Quiz.still_has_q():#if quiz still has questions remaining
    Quiz.next_q()

print("you've completed the quiz")
print(f"your final score was: {Quiz.score}/{Quiz.q_number}")

    #print(question_bank[0].text)
    #print(question_bank[0].answer)
