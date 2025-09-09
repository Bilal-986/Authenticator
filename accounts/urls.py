from django.urls import path
from .views import (
    SignupView,
    LoginView,
    RefreshView,
    TaskListCreateView,
    TaskRetrieveUpdateDestroyView,
)


urlpatterns = [
    path('auth/signup/', SignupView.as_view(), name='auth-signup'),
    path('auth/login/', LoginView.as_view(), name='auth-login'),
    path('auth/refresh/', RefreshView.as_view(), name='auth-refresh'),

    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDestroyView.as_view(), name='task-rud'),
]
