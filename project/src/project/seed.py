from datetime import date
from sqlalchemy import func, select, desc, asc, distinct
from project.models import Group, Teacher, Subject, Student, Grade, Date, session

def select_1():
    stmt = (
        select(
            Student.id,
            Student.full_name,
            func.round(func.avg(Grade.grade), 2).label('avg_grade')
        )
        .join(Grade, Student.id == Grade.student_id)
        .group_by(Student.id)
        .order_by(desc('avg_grade'))
        .limit(5)
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_2():
    stmt = (
        select(
            Student.full_name,
            Subject.name,
            Group.name,
            func.round(func.avg(Grade.grade), 2).label('avg_grade')
        )
        .join(Grade, Student.id == Grade.student_id)
        .join(Group, Student.group_id == Group.id)
        .join(Subject, Grade.subject_id == Subject.id)
        .where(Subject.id == 2)
        .group_by(Student.id, Subject.id, Group.id, Student.full_name, Subject.name, Group.name)
        .order_by(desc('avg_grade'))
        .limit(1)
    )
    
    results = session.execute(stmt).all()
    return print(results)
    
def select_3():
    stmt = (
        select(
            Subject.name,
            Group.name,
            func.round(func.avg(Grade.grade), 2).label('avg_grade')
        )
        .join(Subject, Grade.subject_id == Subject.id)
        .join(Student, Grade.student_id == Student.id)
        .join(Group, Student.group_id == Group.id)
        .where(Subject.id == 3)
        .group_by(Group.id, Subject.id, Grade.id, Subject.name, Group.name)
        .order_by(desc('avg_grade'))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_4():
    stmt = (
        select(
            func.round(func.avg(Grade.grade), 2).label('avg_grade') 
        )
        .join(Subject, Grade.subject_id == Subject.id)
        .join(Student, Grade.student_id == Student.id)
        .join(Group, Student.group_id == Group.id)
        .order_by(desc('avg_grade'))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_5():
    stmt = (
        select(
            Subject.name,
            Teacher.full_name
        )
        .join(Subject, Subject.teacher_id == Teacher.id)
        .order_by(asc(Subject.name))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_6():
    stmt = (
        select(
            Group.name,
            Student.full_name
        )
        .join(Group, Group.id == Student.group_id)
        .where(Group.id == 1)
        .order_by(asc(Student.full_name))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_7():
    stmt = (
        select(
            Student.full_name,
            Subject.name,
            Group.name,
            Grade.grade,
        )
        .join(Group, Student.group_id == Group.id)
        .join(Grade, Student.id == Grade.student_id)
        .join(Subject, Grade.subject_id == Subject.id)
        .where(Subject.id == 5)
        .where(Group.id == 1)
        .order_by(asc(Grade.id))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_8():
    stmt = (
        select(
            Subject.name,
            Teacher.full_name,
            func.round(func.avg(Grade.grade), 2).label('avg_grade')
        )
        .join(Subject, Grade.subject_id == Subject.id)
        .join(Teacher, Subject.teacher_id == Teacher.id)
        .where(Teacher.id == 4)
        .group_by(Subject.name, Teacher.full_name)
        .order_by(desc('avg_grade'))
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_9():
    stmt = (
        select(
            Subject.name,
            Student.full_name,
            Grade.date_received
        )
        .join(Grade, Student.id == Grade.student_id)
        .join(Subject, Grade.subject_id == Subject.id)
        .where(Student.id == 8)
        .order_by(Subject.name, Student.full_name, Grade.date_received)
        .distinct()
    )
    
    results = session.execute(stmt).all()
    return print(results)

def select_10():
    stmt = (
        select(
            Subject.name,
            Student.full_name,
            Teacher.full_name
        )
        .join(Teacher, Subject.teacher_id == Teacher.id)
        .join(Grade, Subject.id == Grade.subject_id)
        .join(Student, Grade.student_id == Student.id)
        .where(Teacher.id == 1)
        .where(Student.id == 2)
        .order_by(Subject.name, Student.full_name, Teacher.full_name)
        .distinct()
    )
    
    results = session.execute(stmt).all()
    return print(results)

if __name__ == '__main__':
    print("\n1: 5 студентів з найвищою середньою оцінкою з усіх предметів".center(20, '-')) 
    select_1()
    print("\n2: 1 студент з найвищою середньою оцінкою з певного предмета".center(20, '-'))
    select_2()
    print("\n3: Середній бал у групах з первного предмета".center(20, '-'))
    select_3()                                          
    print("\n4: Середній бал у потоці".center(20, '-'))
    select_4()
    print("\n5: Курси які викладає певний викладач".center(20, '-'))
    select_5()
    print("\n6: Список студентів у певній групі".center(20, '-'))
    select_6()
    print("\n7: Оцінки студентів у певному предметі у певній групі".center(20, '-'))
    select_7()
    print("\n8: Середній бал який ставить певний викладач зі своїх предметів".center(20, '-'))
    select_8()
    print("\n9: Список курсів які відвідує певний студент".center(20, '-'))
    select_9()
    print("\n10: Список курсів які певному студенту читає певний викладач".center(20, '-'))
    select_10()