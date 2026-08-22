from urllib.parse import uses_query


class Question:
    pass
    def __init__(self , text , answer):
        self.text = text
        self.answer = answer


uses_1 = Question("2+3 = 5" , "True")

#print(uses_1.text)
#print(uses_1.answer)