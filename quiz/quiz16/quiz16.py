# [파이썬 퀴즈16 - 클래스]


# 문제1) 두 점 사이의 거리 구하기
# x, y 좌표를 속성으로 가지는 Point2D 클래스를 만들고
# 두 점 사이의 거리를 구하는 메서드 distance(other) 를 만드세요.
# p1 = Point2D(30, 20), p2 = Point2D(60, 50) → 42.42...
# (피타고라스 정리 : sqrt(a² + b²), math.sqrt 사용)
'''
class Point2D:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def distance(self, other):


p1 = Point2D(30, 20)
p2 = Point2D(60, 50)

'''



# 문제2) 학생 성적 관리
# Student 클래스
# - 속성 : name, scores(딕셔너리 {'국어': 90, ...})
# - 메서드 : total(), average(), grade()  (평균 90 이상 A, 80 이상 B, 70 이상 C, 나머지 F)
# 학생 3명을 만들어 이름, 평균, 학점을 출력하세요.

class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def total(self):
        return 


    def average(self):
        return

    def grade(self):
        return

s1 = Student('가', {'국어': 85, '수학': 90, '사회': 50,})
s2 = Student('나', {'국어': 90, '수학': 50, '사회': 45,})
s3 = Student('다', {'국어': 30, '수학': 70, '사회': 60,})



# 문제3) 상속
# Animal 클래스 (속성 name, 메서드 speak() → '...')
# Dog, Cat 클래스가 Animal 을 상속받아 speak() 를 오버라이딩 하세요.
# Dog → '멍멍', Cat → '야옹'
# 리스트에 여러 동물을 넣고 반복문으로 '이름: 울음소리' 를 출력하세요.
'''
class Animal:
    def __init__(self, name, speak='...'):
        self.name = name
        self.speak = speak

    def sound(self):
        return self.speak

Animals = [
Animal('Dog', '멍멍'),
Animal('Cat', '야옹'),
Animal('소', '음메'),
Animal('오리', '꽥꽥'),
Animal('돼지', '꿀꿀'),
Animal('사자', '어흥')
]

for Animal in Animals:
    print (f'{Animal.name}:  {Animal.speak}')
'''