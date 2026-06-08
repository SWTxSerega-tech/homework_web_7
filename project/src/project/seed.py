import random
from faker import Faker
from datetime import date
from project.models import Group, Teacher, Subject, Student, Grade, Date, session

faker = Faker()

#Заповнення таблиць випадковими даними

groups = ['КН-122', 'КІ-123', 'ІПЗ-121']

for g in groups:
    session.add(Group(name=g))
    
for _ in range(5):
    session.add(Teacher(full_name=faker.name()))
   
subjects = ['Програмування Python', 'Англійська мова', 'Веб-дизайн', "Комп\n'ютерні мережі", 'Основи захисту інформації'] 
for sub in subjects:
    random_teacher_id = random.randint(1, 5)
    session.add(Subject(name=sub, teacher_id=random_teacher_id))
    
for _ in range(30):
    random_group_id = random.randint(1, 3)
    session.add(Student(full_name=faker.name(), group_id=random_group_id))
    
for student_id in range(1, 31):
    for _ in range(20):
        random_subject_id = random.randint(1, 5)
        random_grade = random.randint(60, 100)
        date = faker.date_between(start_date='-1y', end_date='today')
        session.add(Grade(grade=random_grade, student_id=student_id, subject_id=random_subject_id, date_received=date))
     
if __name__ == '__main__':   
    session.commit()
    session.close()
    print('Data added')