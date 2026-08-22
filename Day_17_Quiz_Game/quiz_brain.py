
class QuizBrain:
    def __init__(self, q_list):
        self.q_number = 0
        self.q_list = q_list
        self.score = 0

    def still_has_q(self):
        return self.q_number < len(self.q_list)



    def next_q(self):
        current_q = self.q_list[self.q_number]
        self.q_number += 1
        user_a = input(f"Q.{self.q_number}: {current_q.text} (True/False) ")
        self.check_answer(user_a , current_q.answer)

    def check_answer(self, user_a , current_answer):
        if user_a.lower() == current_answer.lower():
            self.score += 1
            print("you got it right")
        else:
            print("that's wrong")
        print(f"the correct answer was :{current_answer}")
        print(f"your current score is: {self.score}/{self.q_number}")
        print("\n")