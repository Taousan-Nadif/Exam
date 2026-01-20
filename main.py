from abc import ABC,abstractmethod
import html
import requests

class exam_result(ABC):
    @abstractmethod
    def runexam_getresults(self):
        pass
class information(exam_result):
    def __init__(self,name,score,profession,age):
        super().__init__()
        self.__name = name
        self.__score = score
        self.__profession = profession   
        self.__age = age   

class made_questions(information):
    def question1s(self):
        url = "https://opentdb.com/api.php?amount=15&category=17&type=multiple"


        response = requests.get(url)
        data = response.json()
        self.questions = []
        self.answers = []
        for item in data['results']:
             question = html.unescape(item['question'])
             correct= html.unescape(item['correct_answer'])
             self.questions.append(question)
             self.answers.append(correct)




class users_domain(made_questions):
     def user_inputs(self):
          self.useranswers = []
          for n in range(1,16):
               print (f"Q{n}: {self.questions[n-1]}")
               inputs = input(f"Enter your answer : ")
               self.useranswers.append(inputs)

class ask_questions(users_domain):
        def __init__(self, name, score, profession, age):
             super().__init__(name, score, profession, age)

        def check(self):
             self.question1s()           # Load questions
             
             self.user_inputs() 
             self.__score = 0
             for i in range(15):
                if self.useranswers[i].strip().lower() == self.answers[i].strip().lower():
                    print(f"Q{i+1}: ✅ Correct!")
                    self.__score += 1
                else:
                    print(f"Q{i+1}: ❌ Incorrect. Correct answer: {self.answers[i]}")
        def get_ANSWERS(self):
             return self.__score

class final_result(ask_questions):
    def check_results(self):
            score = self.get_ANSWERS()
            print(f"Final score : {score}")
        
            if score<=5:
                print("You did not pass. Performance fell below the required threshold. Reassessment recommended.")
            elif score == 6:
                print("You've passed.\nRole - Junior AI engineer\nSalary-200k per annum")
            elif score == 7:
                print("You've passed.\nRole - Default AI engineer\nSalary-220k per annum")
            elif score == 8:
                print("You've passed.\nRole - Senior AI engineer\nSalary-300k per annum")
            elif score == 9:
                print("You've passed.\nRole - Lead AI engineer\nSalary-350k per annum")
            else:
                print("You've passed.\nRole - Principal AI engineer\nSalary-500k per annum")
    def runexam_getresults(self):
        self.check()
        self.check_results() 
        
        
user = final_result("Taousan",0,"Student",17)
user.runexam_getresults()