from rest_framework import serializers
from .models import (
    Quiz,
    Question,
    Option,
    QuizAttempt,
    AttemptAnswer,
    QuizResult
)


class OptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Option
        fields = ['id', 'option_text', 'is_correct']


class QuestionSerializer(serializers.ModelSerializer):

    options = OptionSerializer(many=True)

    class Meta:
        model = Question
        fields = ['id', 'question_text', 'marks', 'options']

    def validate(self, data):

        options = data.get('options', [])

        if len(options) < 2:
            raise serializers.ValidationError(
                "At least two options are required."
            )

        correct_count = sum(
            1 for option in options
            if option.get('is_correct')
        )

        if correct_count != 1:
            raise serializers.ValidationError(
                "Exactly one correct option is required."
            )

        return data


class QuizSerializer(serializers.ModelSerializer):

    questions = QuestionSerializer(many=True)

    class Meta:
        model = Quiz
        fields = [
            'id',
            'title',
            'description',
            'duration_minutes',
            'is_published',
            'questions'
        ]

    def create(self, validated_data):

        questions_data = validated_data.pop('questions')

        quiz = Quiz.objects.create(**validated_data)

        for question_data in questions_data:

            options_data = question_data.pop('options')

            question = Question.objects.create(
                quiz=quiz,
                **question_data
            )

            for option_data in options_data:
                Option.objects.create(
                    question=question,
                    **option_data
                )

        return quiz


class AdminQuizUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Quiz
        fields = [
            'title',
            'description',
            'duration_minutes',
            'is_published'
        ]


class ParticipantOptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Option
        fields = ['id', 'option_text']


class ParticipantQuestionSerializer(serializers.ModelSerializer):

    options = ParticipantOptionSerializer(many=True)

    class Meta:
        model = Question
        fields = ['id', 'question_text', 'marks', 'options']


class ParticipantQuizSerializer(serializers.ModelSerializer):

    questions = ParticipantQuestionSerializer(many=True)

    class Meta:
        model = Quiz
        fields = [
            'id',
            'title',
            'description',
            'duration_minutes',
            'questions'
        ]


class QuizResultSerializer(serializers.ModelSerializer):

    class Meta:
        model = QuizResult
        fields = [
            'total_marks',
            'marks_obtained',
            'correct_answers',
            'wrong_answers',
            'unanswered',
            'percentage',
            'created_at'
        ]


class AdminQuestionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Question
        fields = ['id', 'quiz', 'question_text', 'marks']


class AdminOptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Option
        fields = ['id', 'question', 'option_text', 'is_correct']