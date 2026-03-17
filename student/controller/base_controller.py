from django.conf.urls.i18n import urlpatterns
from django.urls import path
from .student_controller import *

urlpatterns = [
    path('create/', create_student, name='create'),
    path('list/',get_student),
    path('id/<int:student_id>/',get_student_by_id),
    path('update/<int:student_id>/',update_student),
    path('delete/<int:student_id>/',delete_student),
]