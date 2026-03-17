from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    reg_no = models.IntegerField()
    dept = models.CharField(max_length=100)
    clg = models.CharField(max_length=100)

    class Meta:
        db_table = 'student'

    def __str__(self):
        return self.name
