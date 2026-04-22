""" from django.urls import path
from . import views

urlpatterns = [
   path('students/', views.studentView, name='student_list'),
   path('student/<int:pk>/', views.studentDetailView, name='student_detail'),

   path('employees/',views.Employees.as_view()),
   path('employee/<int:pk>/', views.EmployeeDetails.as_view())

] """

# URL configuration for viewSets and Generic Views
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

# Using Viewsets requires the use of routers to automatically determine the URL conf for the viewset.
router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')

urlpatterns = [
   path('students/', views.studentView, name='student_list'),
   path('student/<int:pk>/', views.studentDetailView, name='student_detail'),
   
   path('', include(router.urls)),

   path('blogs/', views.BlogsView.as_view()),
   path('comments/', views.CommentsView.as_view()),

   path('blogs/<int:pk>/', views.BlogDetails.as_view()),
   path('comments/<int:pk>/', views.CommentDetails.as_view()),
]