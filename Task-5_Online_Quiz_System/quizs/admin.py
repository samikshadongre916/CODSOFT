from django.contrib import admin
from .models import (
    Quiz,
    Question,
    Option,
    QuizAttempt,
    AttemptAnswer,
    QuizResult
)


class OptionInline(admin.TabularInline):
    model = Option
    extra = 2


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'title',
        'duration_minutes',
        'is_published',
        'created_by',
        'created_at'
    ]

    list_filter = ['is_published']
    search_fields = ['title']

    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'question_text',
        'quiz',
        'marks'
    ]

    list_filter = ['quiz']
    search_fields = ['question_text']

    inlines = [OptionInline]


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'option_text',
        'question',
        'is_correct'
    ]

    list_filter = ['is_correct']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'participant',
        'quiz',
        'status',
        'started_at',
        'submitted_at'
    ]

    list_filter = ['status']


@admin.register(AttemptAnswer)
class AttemptAnswerAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'attempt',
        'question',
        'selected_option',
        'is_correct'
    ]


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'attempt',
        'total_marks',
        'marks_obtained',
        'percentage',
        'created_at'
    ]