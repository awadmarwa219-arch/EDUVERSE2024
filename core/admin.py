from django.contrib import admin
from .models import (
    CourseMaterial,
    Strategy,
    StrategyResource,
    Team,
    TeamMember,
    EducationalVideo,
    Question,
    Contribution,
)


class StrategyResourceInline(admin.TabularInline):
    model = StrategyResource
    extra = 1
    verbose_name = "موقع شرح"
    verbose_name_plural = "مواقع تم إنشاؤها أو استخدامها وقت الشرح"


@admin.register(CourseMaterial)
class CourseMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'description')


@admin.register(Strategy)
class StrategyAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'description', 'content')
    inlines = [StrategyResourceInline]


@admin.register(StrategyResource)
class StrategyResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'strategy', 'resource_type', 'url', 'file', 'created_at')
    list_filter = ('strategy', 'resource_type')
    search_fields = ('title', 'description', 'url')


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'project_title')
    search_fields = ('name', 'project_title')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'team', 'role')
    list_filter = ('team',)
    search_fields = ('name', 'role')


@admin.register(EducationalVideo)
class EducationalVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'description')


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'question_type', 'strategy')
    list_filter = ('question_type', 'strategy')
    search_fields = ('question_text',)


@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    list_display = ('title', 'student_name', 'created_at')
    search_fields = ('title', 'student_name', 'description')