
from decimal import Decimal

from django.db import transaction
from django.db.models import Count, Avg, Max
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework import status, serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema, inline_serializer

from .models import (
    Quiz,
    Question,
    Option,
    QuizAttempt,
    AttemptAnswer,
    QuizResult
)

from .serializers import (
    QuizSerializer,
    AdminQuizUpdateSerializer,
    ParticipantQuizSerializer,
    QuizResultSerializer,
    AdminQuestionSerializer,
    AdminOptionSerializer
)

from .permissions import IsQuizAdmin


# SCHEMA SERIALIZERS

SubmitAnswerSerializer = inline_serializer(
    name='SubmitAnswer',
    fields={
        'question': serializers.IntegerField(),
        'selected_option': serializers.IntegerField(
            allow_null=True,
            required=False
        )
    }
)

SubmitQuizSerializer = inline_serializer(
    name='SubmitQuiz',
    fields={
        'answers': serializers.ListField(
            child=SubmitAnswerSerializer
        )
    }
)

MessageResponseSerializer = inline_serializer(
    name='MessageResponse',
    fields={
        'message': serializers.CharField()
    }
)

QuizCreateResponseSerializer = inline_serializer(
    name='QuizCreateResponse',
    fields={
        'message': serializers.CharField(),
        'quiz': QuizSerializer()
    }
)

QuizUpdateResponseSerializer = inline_serializer(
    name='QuizUpdateResponse',
    fields={
        'message': serializers.CharField(),
        'quiz': AdminQuizUpdateSerializer()
    }
)

StartQuizResponseSerializer = inline_serializer(
    name='StartQuizResponse',
    fields={
        'message': serializers.CharField(),
        'attempt_id': serializers.IntegerField(),
        'quiz_id': serializers.IntegerField(required=False),
        'started_at': serializers.DateTimeField(required=False)
    }
)

SubmitQuizResponseSerializer = inline_serializer(
    name='SubmitQuizResponse',
    fields={
        'message': serializers.CharField(),
        'result': QuizResultSerializer()
    }
)

LeaderboardSerializer = inline_serializer(
    name='Leaderboard',
    fields={
        'participant': serializers.CharField(),
        'marks_obtained': serializers.IntegerField(),
        'total_marks': serializers.IntegerField(),
        'percentage': serializers.DecimalField(
            max_digits=5,
            decimal_places=2
        )
    }
)

LeaderboardListSerializer = serializers.ListSerializer(
    child=LeaderboardSerializer
)

PerformanceSerializer = inline_serializer(
    name='Performance',
    fields={
        'total_attempts': serializers.IntegerField(),
        'completed_quizzes': serializers.IntegerField(),
        'average_percentage': serializers.DecimalField(
            max_digits=5,
            decimal_places=2
        ),
        'highest_percentage': serializers.DecimalField(
            max_digits=5,
            decimal_places=2
        )
    }
)


# PAGINATED RESPONSE SERIALIZERS

QuizPaginationSerializer = inline_serializer(
    name='QuizPagination',
    fields={
        'count': serializers.IntegerField(),
        'next': serializers.URLField(allow_null=True),
        'previous': serializers.URLField(allow_null=True),
        'results': QuizSerializer(many=True)
    }
)

QuestionPaginationSerializer = inline_serializer(
    name='QuestionPagination',
    fields={
        'count': serializers.IntegerField(),
        'next': serializers.URLField(allow_null=True),
        'previous': serializers.URLField(allow_null=True),
        'results': AdminQuestionSerializer(many=True)
    }
)

OptionPaginationSerializer = inline_serializer(
    name='OptionPagination',
    fields={
        'count': serializers.IntegerField(),
        'next': serializers.URLField(allow_null=True),
        'previous': serializers.URLField(allow_null=True),
        'results': AdminOptionSerializer(many=True)
    }
)

ParticipantQuizPaginationSerializer = inline_serializer(
    name='ParticipantQuizPagination',
    fields={
        'count': serializers.IntegerField(),
        'next': serializers.URLField(allow_null=True),
        'previous': serializers.URLField(allow_null=True),
        'results': ParticipantQuizSerializer(many=True)
    }
)

QuizHistoryPaginationSerializer = inline_serializer(
    name='QuizHistoryPagination',
    fields={
        'count': serializers.IntegerField(),
        'next': serializers.URLField(allow_null=True),
        'previous': serializers.URLField(allow_null=True),
        'results': QuizResultSerializer(many=True)
    }
)


# PAGINATION

def paginate_queryset(queryset, request, serializer_class):
    paginator = PageNumberPagination()
    paginator.page_size = 10
    paginator.page_size_query_param = 'page_size'
    paginator.max_page_size = 50

    page = paginator.paginate_queryset(queryset, request)
    serializer = serializer_class(page, many=True)

    return paginator.get_paginated_response(serializer.data)


# ADMIN - QUIZZES

@extend_schema(
    methods=['GET'],
    tags=['Admin - Quizzes'],
    responses=QuizPaginationSerializer
)
@extend_schema(
    methods=['POST'],
    tags=['Admin - Quizzes'],
    request=QuizSerializer,
    responses={201: QuizCreateResponseSerializer}
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_quizzes(request):

    if request.method == 'GET':
        quizzes = Quiz.objects.all().order_by('-created_at')
        return paginate_queryset(quizzes, request, QuizSerializer)

    serializer = QuizSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(created_by=request.user)

        return Response(
            {
                "message": "Quiz created successfully.",
                "quiz": serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    methods=['GET'],
    tags=['Admin - Quizzes'],
    responses=QuizSerializer
)
@extend_schema(
    methods=['PUT', 'PATCH'],
    tags=['Admin - Quizzes'],
    request=AdminQuizUpdateSerializer,
    responses=QuizUpdateResponseSerializer
)
@extend_schema(
    methods=['DELETE'],
    tags=['Admin - Quizzes'],
    responses=MessageResponseSerializer
)
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_quiz_detail(request, pk):

    quiz = get_object_or_404(Quiz, pk=pk)

    if request.method == 'GET':
        serializer = QuizSerializer(quiz)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        serializer = AdminQuizUpdateSerializer(
            quiz,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Quiz updated successfully.",
                "quiz": serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    quiz.delete()

    return Response(
        {"message": "Quiz deleted successfully."},
        status=status.HTTP_200_OK
    )


# ADMIN - QUESTIONS

@extend_schema(
    methods=['GET'],
    tags=['Admin - Questions'],
    responses=QuestionPaginationSerializer
)
@extend_schema(
    methods=['POST'],
    tags=['Admin - Questions'],
    request=AdminQuestionSerializer,
    responses={201: AdminQuestionSerializer}
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_questions(request):

    if request.method == 'GET':
        queryset = Question.objects.select_related('quiz').order_by('id')

        quiz_id = request.query_params.get('quiz')

        if quiz_id:
            queryset = queryset.filter(quiz_id=quiz_id)

        return paginate_queryset(queryset, request, AdminQuestionSerializer)

    serializer = AdminQuestionSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    methods=['GET'],
    tags=['Admin - Questions'],
    responses=AdminQuestionSerializer
)
@extend_schema(
    methods=['PUT', 'PATCH'],
    tags=['Admin - Questions'],
    request=AdminQuestionSerializer,
    responses=AdminQuestionSerializer
)
@extend_schema(
    methods=['DELETE'],
    tags=['Admin - Questions'],
    responses=MessageResponseSerializer
)
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_question_detail(request, pk):

    question = get_object_or_404(Question, pk=pk)

    if request.method == 'GET':
        serializer = AdminQuestionSerializer(question)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        serializer = AdminQuestionSerializer(
            question,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    question.delete()

    return Response(
        {"message": "Question deleted successfully."},
        status=status.HTTP_200_OK
    )


# ADMIN - OPTIONS

@extend_schema(
    methods=['GET'],
    tags=['Admin - Options'],
    responses=OptionPaginationSerializer
)
@extend_schema(
    methods=['POST'],
    tags=['Admin - Options'],
    request=AdminOptionSerializer,
    responses={201: AdminOptionSerializer}
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_options(request):

    if request.method == 'GET':
        queryset = Option.objects.select_related('question').order_by('id')

        question_id = request.query_params.get('question')

        if question_id:
            queryset = queryset.filter(question_id=question_id)

        return paginate_queryset(queryset, request, AdminOptionSerializer)

    serializer = AdminOptionSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    methods=['GET'],
    tags=['Admin - Options'],
    responses=AdminOptionSerializer
)
@extend_schema(
    methods=['PUT', 'PATCH'],
    tags=['Admin - Options'],
    request=AdminOptionSerializer,
    responses=AdminOptionSerializer
)
@extend_schema(
    methods=['DELETE'],
    tags=['Admin - Options'],
    responses=MessageResponseSerializer
)
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def admin_option_detail(request, pk):

    option = get_object_or_404(Option, pk=pk)

    if request.method == 'GET':
        serializer = AdminOptionSerializer(option)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        serializer = AdminOptionSerializer(
            option,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    option.delete()

    return Response(
        {"message": "Option deleted successfully."},
        status=status.HTTP_200_OK
    )


# ADMIN - LEADERBOARD

@extend_schema(
    tags=['Admin - Leaderboard'],
    responses=LeaderboardListSerializer
)
@api_view(['GET'])
@permission_classes([IsAuthenticated, IsQuizAdmin])
def quiz_leaderboard(request, quiz_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)

    results = QuizResult.objects.filter(
        attempt__quiz=quiz
    ).select_related(
        'attempt',
        'attempt__participant'
    ).order_by(
        '-marks_obtained',
        'created_at'
    )

    leaderboard = []

    for result in results:
        leaderboard.append({
            "participant": result.attempt.participant.username,
            "marks_obtained": result.marks_obtained,
            "total_marks": result.total_marks,
            "percentage": result.percentage
        })

    return Response(leaderboard)


# PARTICIPANT - QUIZZES

@extend_schema(
    tags=['Participant - Quizzes'],
    responses=ParticipantQuizPaginationSerializer
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def published_quizzes(request):

    quizzes = Quiz.objects.filter(
        is_published=True
    ).order_by('-created_at')

    return paginate_queryset(quizzes, request, ParticipantQuizSerializer)


# PARTICIPANT - ATTEMPTS

@extend_schema(
    tags=['Participant - Attempts'],
    responses={
        201: StartQuizResponseSerializer,
        200: StartQuizResponseSerializer
    }
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def start_quiz(request, quiz_id):

    quiz = get_object_or_404(
        Quiz,
        id=quiz_id,
        is_published=True
    )

    if not quiz.questions.exists():
        return Response(
            {"error": "This quiz has no questions."},
            status=status.HTTP_400_BAD_REQUEST
        )

    existing_attempt = QuizAttempt.objects.filter(
        participant=request.user,
        quiz=quiz,
        status=QuizAttempt.IN_PROGRESS
    ).first()

    if existing_attempt:
        return Response(
            {
                "message": "You already have an attempt in progress.",
                "attempt_id": existing_attempt.id
            },
            status=status.HTTP_200_OK
        )

    attempt = QuizAttempt.objects.create(
        participant=request.user,
        quiz=quiz
    )

    return Response(
        {
            "message": "Quiz started successfully.",
            "attempt_id": attempt.id,
            "quiz_id": quiz.id,
            "started_at": attempt.started_at
        },
        status=status.HTTP_201_CREATED
    )


@extend_schema(
    tags=['Participant - Attempts'],
    request=SubmitQuizSerializer,
    responses={201: SubmitQuizResponseSerializer}
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
@transaction.atomic
def submit_quiz(request, attempt_id):

    attempt = get_object_or_404(
        QuizAttempt.objects.select_for_update(),
        id=attempt_id,
        participant=request.user,
        status=QuizAttempt.IN_PROGRESS
    )

    answers = request.data.get('answers', [])

    if not isinstance(answers, list):
        return Response(
            {"error": "Answers must be a list."},
            status=status.HTTP_400_BAD_REQUEST
        )

    questions = list(Question.objects.filter(quiz=attempt.quiz))

    question_dict = {question.id: question for question in questions}
    submitted_answers = {}

    for answer in answers:

        if not isinstance(answer, dict):
            return Response(
                {"error": "Invalid answer format."},
                status=status.HTTP_400_BAD_REQUEST
            )

        question_id = answer.get('question')

        if not isinstance(question_id, int) or isinstance(question_id, bool):
            return Response(
                {"error": "Invalid question ID."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if question_id not in question_dict:
            return Response(
                {"error": "Question does not belong to this quiz."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if question_id in submitted_answers:
            return Response(
                {"error": "Duplicate question answers are not allowed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        option_id = answer.get('selected_option')

        if option_id is not None:

            if not isinstance(option_id, int) or isinstance(option_id, bool):
                return Response(
                    {"error": "Invalid option ID."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            option = Option.objects.filter(
                id=option_id,
                question_id=question_id
            ).first()

            if option is None:
                return Response(
                    {"error": "Selected option does not belong to this question."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        else:
            option = None

        submitted_answers[question_id] = option

    correct_count = 0
    wrong_count = 0
    marks_obtained = 0
    unanswered = 0

    for question in questions:

        selected_option = submitted_answers.get(question.id)

        is_correct = (
            selected_option is not None
            and selected_option.is_correct
        )

        AttemptAnswer.objects.create(
            attempt=attempt,
            question=question,
            selected_option=selected_option,
            is_correct=is_correct
        )

        if selected_option is None:
            unanswered += 1

        elif is_correct:
            correct_count += 1
            marks_obtained += question.marks

        else:
            wrong_count += 1

    total_marks = sum(question.marks for question in questions)

    percentage = (
        (
            Decimal(marks_obtained) * Decimal('100')
            / Decimal(total_marks)
        ).quantize(Decimal('0.01'))
        if total_marks
        else Decimal('0.00')
    )

    attempt.status = QuizAttempt.COMPLETED
    attempt.submitted_at = timezone.now()
    attempt.save(update_fields=['status', 'submitted_at'])

    result = QuizResult.objects.create(
        attempt=attempt,
        total_marks=total_marks,
        marks_obtained=marks_obtained,
        correct_answers=correct_count,
        wrong_answers=wrong_count,
        unanswered=unanswered,
        percentage=percentage
    )

    return Response(
        {
            "message": "Quiz submitted successfully.",
            "result": QuizResultSerializer(result).data
        },
        status=status.HTTP_201_CREATED
    )


# PARTICIPANT - HISTORY

@extend_schema(
    tags=['Participant - History'],
    responses=QuizHistoryPaginationSerializer
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_quiz_history(request):

    results = QuizResult.objects.filter(
        attempt__participant=request.user
    ).order_by('-created_at')

    return paginate_queryset(results, request, QuizResultSerializer)


# PARTICIPANT - PERFORMANCE

@extend_schema(
    tags=['Participant - Performance'],
    responses=PerformanceSerializer
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_performance(request):

    attempts = QuizAttempt.objects.filter(participant=request.user)

    results = QuizResult.objects.filter(
        attempt__participant=request.user
    )

    statistics = results.aggregate(
        total_quizzes=Count('id'),
        average_percentage=Avg('percentage'),
        highest_percentage=Max('percentage')
    )

    return Response({
        "total_attempts": attempts.count(),
        "completed_quizzes": statistics['total_quizzes'],
        "average_percentage": statistics['average_percentage'] or 0,
        "highest_percentage": statistics['highest_percentage'] or 0
    })
