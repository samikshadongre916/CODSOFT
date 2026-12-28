from django.urls import path
from . import views


urlpatterns = [

    # Admin Quiz URLs

    path(
        'admin/quizzes/',
        views.admin_quizzes,
        name='admin-quizzes'
    ),

    path(
        'admin/quizzes/<int:pk>/',
        views.admin_quiz_detail,
        name='admin-quiz-detail'
    ),

    path(
        'admin/quizzes/<int:quiz_id>/leaderboard/',
        views.quiz_leaderboard,
        name='quiz-leaderboard'
    ),

    # Admin Question URLs

    path(
        'admin/questions/',
        views.admin_questions,
        name='admin-questions'
    ),

    path(
        'admin/questions/<int:pk>/',
        views.admin_question_detail,
        name='admin-question-detail'
    ),

    # Admin Option URLs

    path(
        'admin/options/',
        views.admin_options,
        name='admin-options'
    ),

    path(
        'admin/options/<int:pk>/',
        views.admin_option_detail,
        name='admin-option-detail'
    ),

    # Participant URLs

    path(
        'quizzes/',
        views.published_quizzes,
        name='published-quizzes'
    ),

    path(
        'quizzes/<int:quiz_id>/start/',
        views.start_quiz,
        name='start-quiz'
    ),

    path(
        'attempts/<int:attempt_id>/submit/',
        views.submit_quiz,
        name='submit-quiz'
    ),

    path(
        'my-history/',
        views.my_quiz_history,
        name='my-quiz-history'
    ),

    path(
        'my-performance/',
        views.my_performance,
        name='my-performance'
    ),

]