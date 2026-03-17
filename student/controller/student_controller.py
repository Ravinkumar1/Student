from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from ..service.student_service import StudentService

@api_view(['POST'])
def create_student(request):
    student_service = StudentService()
    student_id = student_service.create(request.data)
    return Response({"message": "Student created", "student_id": student_id},status = status.HTTP_201_CREATED)

@api_view(['GET'])
def get_student(request):
    student_service = StudentService()
    students = student_service.get_all()
    return Response({"students": students},status=status.HTTP_200_OK)

@api_view(['GET'])
def get_student_by_id(request,student_id):
    student_service = StudentService()
    student = student_service.get_by_id(student_id)
    return Response({"student": student},status=status.HTTP_200_OK)

@api_view(['PUT'])
def update_student(request,student_id):
    student_service = StudentService()
    student = student_service.update(student_id,request.data)
    return Response({"message": "Student updated"},status=status.HTTP_200_OK)
@api_view(['DELETE'])
def delete_student(request,student_id):
    student_service = StudentService()
    student_service.delete(student_id)
    return Response({"message": "Student deleted"},status=status.HTTP_204_NO_CONTENT)
