from django.contrib import admin
from .models import Category, Quiz, Question, AnswerOption, UserAnswer

# Register your models here.
class AnswerOptionInline(admin.TabularInline):
    model = AnswerOption
    extra = 2

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'is_published')
    list_filter = ('category', 'is_published')
    search_fields = ('title',)
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'quiz', 'question_type', 'order')
    list_filter = ('quiz', 'question_type')
    inlines = [AnswerOptionInline]

@admin.register(AnswerOption)
class AnswerOptionAdmin(admin.ModelAdmin):
    list_display = ('text', 'question', 'is_correct')
    list_filter = ('question', 'is_correct')

@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):
    class UserAnswerAdmin(admin.ModelAdmin):
        list_display = ('attempt', 'question', 'is_correct')