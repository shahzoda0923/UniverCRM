from django.urls import path
from .views import *


urlpatterns = [
    path('', home_page, name='home_page'),
    path('login', login_page, name='login_page'),
    path('logout', logout_page, name='logout_page'),

    path('faculty/list/', faculty_list, name='faculty_list'),
    path('faculty/create', faculty_create, name='faculty_create'),
    path('faculty/edit/<int:pk>', faculty_edit, name='faculty_edit'),
    path('faculty/delete/<int:pk>', faculty_delete, name='faculty_delete'),

    path('kanfedra/list/', kanfedra_list, name='kanfedra_list'),
    path('kanfedra/create/', kanfedra_create, name='kanfedra_create'),
    path('kanfedra/edit/<int:pk>', kanfedra_edit, name='kanfedra_edit'),
    path('kanfedra/delete/<int:pk>', kanfedra_delete, name='kanfedra_delete'),

    path('subject/list/', subject_list, name='subject_list'),
    path('subject/create/', subject_create, name='subject_create'),
    path('subject/edit/<int:pk>', subject_edit, name='subject_edit'),
    path('subject/delete/<int:pk>', subject_delete, name='subject_delete'),

    path('teacher/list/', teacher_list, name='teacher_list'),
    path('teacher/create/', teacher_create, name='teacher_create'),
    path('teacher/edit/<int:pk>', teacher_edit, name='teacher_edit'),
    path('teacher/delete/<int:pk>', teacher_delete, name='teacher_delete'),

    path('group/list/', group_list, name='group_list'),
    path('group/create/', group_create, name='group_create'),
    path('group/edit/<int:pk>', group_edit, name='group_edit'),
    path('group/delete/<int:pk>', group_delete, name='group_delete'),

    path('student/list/', student_list, name='student_list'),
    path('student/create/', student_create, name='student_create'),
    path('student/edit/<int:pk>', student_edit, name='student_edit'),
    path('student/delete/<int:pk>', student_delete, name='student_delete'),
]