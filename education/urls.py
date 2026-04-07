from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import RegisterView, CourseViewSet, LessonViewSet, ProfileViewSet

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'profiles', ProfileViewSet)

urlpatterns = [
    path('register/', RegisterView.as_view()),
]

urlpatterns += router.urls