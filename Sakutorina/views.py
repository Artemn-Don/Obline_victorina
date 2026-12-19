from django.shortcuts import render
from django.db import transaction
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect
from .models import Quiz, Question, AnswerOption, UserAnswer, Attempt, Category, QuizResult
from .forms import QuizForm, QuestionForm, AnswerOptionFormSet, QuizResultForm

# Create your views here.
def quiz_list(request):
    quizes = Quiz.objects.filter(is_published=True).select_related('category').annotate(question_count=Count("questions")) 
    search_query = request.GET.get('search', '').strip()
    category_id = request.GET.get('category', '').strip()
    if search_query:
        quizes = quizes.filter(Q(title__icontains=search_query) | Q(description__icontains=search_query))
    if category_id:
        quizes = quizes.filter(category_id=category_id) 
    categories = Category.objects.all()
    return render(request, 'index.html', {'quizes': quizes, 'categories': categories, 'search_query': search_query, 'category_id': category_id})

def quiz_detail(request, pk):
    quiz = get_object_or_404(Quiz.objects.annotate(question_count=Count("questions")), pk=pk, is_published=True)
    return render(request, 'quizes/quiz_detail.html', {'quiz': quiz})

def quiz_create(request):
    if request.method == 'POST':
        quiz_form = QuizForm(request.POST)
        if quiz_form.is_valid():
            quiz = quiz_form.save(commit=False)
            quiz.is_published = True
            quiz.save()
            return redirect('quiz_detail', pk=quiz.pk)
    else:
        quiz_form = QuizForm()
    return render(request, 'quizes/quiz_create.html', {'quiz_form': quiz_form})

def question_create(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    if request.method == 'POST':
        question_form = QuestionForm(request.POST)
        answer_option_formset = AnswerOptionFormSet(request.POST)
        if question_form.is_valid() and answer_option_formset.is_valid():
            with transaction.atomic():
                question = question_form.save(commit=False)
                question.quiz = quiz
                question.save()
                answer_options = answer_option_formset.save(commit=False)
                for option in answer_options:
                    option.question = question
                    option.save()
            return redirect('quiz_detail', pk=quiz.pk)
    else:
        question_form = QuestionForm()
        answer_option_formset = AnswerOptionFormSet()
    return render(request, 'quizes/question_create.html', {'quiz': quiz, 'question_form': question_form, 'answer_option_formset': answer_option_formset})

def answer_option_create(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    if request.method == 'POST':
        answer_option_form = AnswerOptionFormSet(request.POST)
        if answer_option_form.is_valid():
            answer_options = answer_option_form.save(commit=False)
            for option in answer_options:
                option.question = question
                option.save()
            return redirect('quiz_detail', pk=question.quiz.pk)
    else:
        answer_option_form = AnswerOptionFormSet()
    return render(request, 'quizes/answer_option_create.html', {'question': question, 'answer_option_form': answer_option_form})

def quiz_result(request):
    if request.method == 'POST':
        form = QuizResultForm(request.POST)
        if form.is_valid():
            finished_at = form.cleaned_data['finished_at']
            score = form.cleaned_data['score']
            total_questions = form.cleaned_data['total_questions']
            quiz_result = QuizResult.objects.create(
                finished_at=finished_at,
                score=score,
                total_questions=total_questions
            )
            return render(request, 'quizes/quiz_result.html', {'quiz_result': quiz_result})
    else:
        form = QuizResultForm()
    return render(request, 'quizes/quiz_result.html', {'form': form})

