from django.contrib.admin import forms
from django.db import models
from Obline_victorina.Sakutorina.views import answer_option_create, question_create, quiz_create, quiz_result

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Quiz(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="quizzes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Question(models.Model):
    SINGLE = "single"
    MULTIPLE = "multiple"

    QUESTION_TYPES = [
        (SINGLE, "Одна правильна відповідь"),
        (MULTIPLE, "Кілька правильних відповідей"),
    ]

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )
    text = models.TextField()
    question_type = models.CharField(
        max_length=10,
        choices=QUESTION_TYPES,
        default=SINGLE
    )
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.text


class AnswerOption(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options"
    )
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.text


class Attempt(models.Model):
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="attempts"
    )
    started_at = models.DateTimeField(auto_now_add=True)
    correct_count = models.PositiveIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=0)

    @property
    def score_percent(self):
        if self.total_questions == 0:
            return 0

        return round(
            self.correct_count / self.total_questions * 100
        )

    def __str__(self):
        return f"{self.quiz.title} — {self.started_at}"


class UserAnswer(models.Model):
    attempt = models.ForeignKey(
        Attempt,
        on_delete=models.CASCADE,
        related_name="user_answers"
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="user_answers"
    )
    selected_options = models.ManyToManyField(
        AnswerOption,
        related_name="user_answers",
        blank=True
    )
    is_correct = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["attempt", "question"],
                name="unique_question_per_attempt"
            )
        ]

    def __str__(self):
        return f"{self.attempt} — {self.question}"  

class QuizResult(models.Model):
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="results"
    )
    user = models.ForeignKey(
        on_delete=models.CASCADE,
        related_name="quiz_results"
    )
    finished_at = models.DateTimeField(auto_now_add=True)
    score = models.PositiveIntegerField()
    total_questions = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - {self.score}/{self.total_questions}"

class QuizCreateForm(forms.ModelForm):
    class Meta:
        model = Quiz
        views = quiz_create
        fields = ['title', 'description', 'category', 'is_published']

class QuestionCreateForm(forms.ModelForm):
    class Meta:
        model = Question
        views = question_create
        fields = ['text', 'question_type', 'order']

class AnswerOptionCreateForm(forms.ModelForm):
    class Meta:
        model = AnswerOption
        views = answer_option_create
        fields = ['text', 'is_correct', 'order']

class QuizResultCreateForm(forms.ModelForm):
    class Meta:
        model = QuizResult
        views = quiz_result
        fields = ['quiz', 'user', 'finished_at', 'score', 'total_questions']