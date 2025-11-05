from django.urls import path

from rest_framework import routers
from .views import StudentViewSet, CourseViewSet

router = routers.DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'courses', CourseViewSet)

urlpatterns = router.urls
