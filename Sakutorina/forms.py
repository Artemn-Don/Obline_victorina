from django import forms
from django.forms import inlineformset_factory

from .models import Quiz, Question, AnswerOption


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ["title", "description", "category"]


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["text", "question_type"]


class AnswerOptionForm(forms.ModelForm):
    class Meta:
        model = AnswerOption
        fields = ["text", "is_correct"]


AnswerOptionFormSet = inlineformset_factory(
    Question,
    AnswerOption,
    form=AnswerOptionForm,
    extra=4,
    can_delete=True,
    min_num=2,
    validate_min=True
)

class QuizResultForm(forms.Form):
    finished_at = forms.DateTimeField(widget=forms.HiddenInput())
    score = forms.IntegerField(widget=forms.HiddenInput())
    total_questions = forms.IntegerField(widget=forms.HiddenInput())