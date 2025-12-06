import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer

class StudentView(APIView):
    
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
     
        print("Details:")
        print(json.dumps(serializer.data, indent=4))
        print("---------------------------")

        return Response(serializer.data, status=status.HTTP_200_OK)
   
    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            student = serializer.save()
 
            print("Details:")
            print(json.dumps(serializer.data, indent=4))
            print("----------------------------")

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
