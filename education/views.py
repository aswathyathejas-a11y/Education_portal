from .serializers import (CourseSerializer,LessonSerializer,ProfileSerializer,UserSerializer)
from .models import Course,Profile,Lesson
from django.contrib.auth.models import User
from rest_framework import viewsets,generics,permissions

class CourseViewSet(viewsets.ModelViewSet):
    queryset=Course.objects.all()
    serializer_class=CourseSerializer
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer