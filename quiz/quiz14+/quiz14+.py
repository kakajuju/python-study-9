

# 문제1) Person 클래스
# 사람을 표현하는 Person 클래스를 만드세요.
# - 속성 : 이름, 성별, 나이, 키, 몸무게, 직업, 혈액형, 건강상태, 수면중여부
# - 객체를 만들 때 이름, 나이, 키, 수면중여부만 받고, 나머지는 나중에 값을 넣을 수 있도록
# - 사람 두 명을 만들어서 속성을 출력하세요.
# ※ 매개변수 기본값을 활용합니다.
'''
class Person:
                    # '제임스', '남자', 30, 173, 75, '군인', 'B+', '양호', 'false'
    def __init__(self, name,  age, height, sleep, weight=None, occupation=None, blood=None, health=None,  gender=None,): 
        self.name = name
        self.gender = gender
        self.age = age
        self.height = height
        self.weight = weight
        self.occupation = occupation
        self.blood = blood
        self.health = health
        self.sleep = sleep

    def introduce(self):
        print(self.name,self.gender,self.age,self.gender,self.height,self.weight,self.occupation,self.blood,self.health ,self.sleep )

# james = Person('제임스', '남자', 30, 173, 75, '군인', 'B+', '양호', 'false')
# maria = Person('마리아', '여자', 27, 165, 54, '미용사', 'A+', '감기', 'false')
james = Person('제임스', 30, 173, False)
maria = Person('마리아', 27, 165, False)


james.gender = '남자'
james.weight = 75
james.occupation = '군인'
james.blood = 'B+'
james.health = '양호'

maria.gender = '여자'
maria.weight = 54
maria.occupation = '미용사'
maria.blood = 'A+'
maria.health = '감기'

james.introduce()
maria.introduce()

'''
# 문제2) Monitor 클래스
# - 속성 : 인치(inch), 제조사(company), 모델명(model)
# - 생성자에서 세 값을 모두 받아서 저장
# - print_info() : 아래 형태로 정보 출력
# 제조사:삼성 모델명:더프레임 인치:65인치
# 제조사:LG 모델명:올레드 인치:80인치

class Monitor:
    def __init__(self, inch, company, model)
        self.inch = inch
        self.company = company
        self.model = model

print_info()



# 문제3) TV 클래스
# 아래 실행 코드가 동작하도록 TV 클래스를 만드세요.
# my_tv = TV('LG', 2021, 43)
# my_tv.show()                → LG제품 2021년형 43인치 TV




# 문제4) 도형 클래스
# 아래 실행 코드가 동작하도록 Circle, Rectangle, Triangle 클래스를 만드세요.
# circle = Circle()
# circle.set_radius(5)
# print('넓이 :', circle.get_area())       # 반지름 * 반지름 * 3.14

# rec = Rectangle(10, 5)
# print('넓이 :', rec.get_area())          # 밑변 * 높이

# tri = Triangle()
# tri.set_size(6, 8)
# print('넓이 :', tri.get_area())          # 밑변 * 높이 / 2