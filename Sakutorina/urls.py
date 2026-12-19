from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_list, name='index'),
    path('<int:pk>/', views.quiz_detail, name='quiz_detail'),
    path('create/', views.quiz_create, name='quiz_create'),
    path('questions/create/<int:quiz_id>/', views.question_create, name='question_create'),
    path('answer-options/create/<int:question_id>/', views.answer_option_create, name='answer_option_create'),
    path('quizresult/', views.quiz_result, name='quiz_result'),
]
