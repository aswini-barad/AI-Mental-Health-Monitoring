
from django.urls import path
from . import views

urlpatterns = [
    # Main dashboard
    path('', views.dashboard, name='dashboard'),

    # Mental health monitoring
    path('mood/', views.mood, name='mood'),
    path('sleep/', views.sleep, name='sleep'),
    path('journal/', views.journal, name='journal'),
    path('stress/', views.stress, name='stress'),
    path('breathing/', views.breathing, name='breathing'),

    # Facial expression detection
    path(
        'facial-expression/',
        views.facial_expression,
        name='facial_expression'
    ),
    path(
        'detect-facial-expression/',
        views.detect_facial_expression,
        name='detect_facial_expression'
    ),

    # Heart rate monitoring
    path('heart-rate/', views.heart_rate, name='heart_rate'),
    path('heart-rate-api/', views.heart_rate_api, name='heart_rate_api'),

    # AI distress prediction
    path(
        'distress-prediction/',
        views.distress_prediction,
        name='distress_prediction'
    ),

    # Recommendations
    path('recommendations/', views.recommendations, name='recommendations'),
    path(
        'recommendation-history/',
        views.recommendation_history,
        name='recommendation_history'
    ),
    path(
        'recommendation-history/delete/<int:id>/',
        views.delete_recommendation,
        name='delete_recommendation'
    ),
    path(
        'recommendation-history/clear/',
        views.clear_recommendation_history,
        name='clear_recommendation_history'
    ),
]
