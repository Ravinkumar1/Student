from os import name

from student.models import Student


class StudentService:
    @staticmethod
    def create(data):
        student = Student.objects.create(
            name = data.get('name'),
            reg_no = data.get('reg_no'),
            dept = data.get('dept'),
            clg = data.get('clg'),
        )
        return student.id

    @staticmethod
    def get_all():
        students = Student.objects.all()
        return list(students.values())
    @staticmethod
    def get_by_id(student_id):
        student = Student.objects.filter(id=student_id).values().first()
        return student

    @staticmethod
    def update(student_id,data):
        Student.objects.filter(id=student_id).update(
            name = data.get('name'),
            reg_no = data.get('reg_no'),
            dept = data.get('dept'),
            clg = data.get('clg'),
        )

    @staticmethod
    def delete(student_id):
        Student.objects.filter(id=student_id).delete()

