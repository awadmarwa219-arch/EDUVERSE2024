from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.db.models import Q
from django.contrib import messages

from .models import (
    CourseMaterial,
    Strategy,
    Team,
    TeamMember,
    EducationalVideo,
    Question,
    Contribution,
)


def home(request):
    return render(request, 'core/home.html')


def section(request, slug):

    pages = {
        'about': 'About',
        'content': 'Course Content',
        'teams': 'Our Teams',
        'quizzes': 'Quizzes',
        'contributions': 'Contributions',
    }

    title = pages.get(slug, 'EDUVERSE')

    context = {
        'page_title': title,
    }

    # محتوى المقرر والاستراتيجيات
    if slug == 'content':
        context['materials'] = CourseMaterial.objects.all().order_by('-created_at')
        context['strategies'] = Strategy.objects.all().order_by('created_at')

    # الفرق وأعضاء كل فريق
    elif slug == 'teams':
        teams_qs = Team.objects.prefetch_related('members').all()
        all_strategies = list(Strategy.objects.all())
        teams_data = []
        for t in teams_qs:
            img_url = t.image.url if getattr(t, 'image', None) else None
            if not img_url:
                t_name = (t.name or "").strip().casefold()
                for s in all_strategies:
                    s_title = (s.title or "").strip().casefold()
                    if s.image and (t_name in s_title or s_title in t_name):
                        img_url = s.image.url
                        break
            teams_data.append({
                'team': t,
                'display_image': img_url,
            })
        context['teams_data'] = teams_data

    # بنك الأسئلة
    elif slug == 'quizzes':
        context['questions'] = Question.objects.all()
        strategies_with_counts = []
        for s in Strategy.objects.all().order_by('created_at'):
            q_count = s.questions.count()
            strategies_with_counts.append({
                'strategy': s,
                'question_count': q_count,
            })
        general_count = Question.objects.filter(strategy__isnull=True).count()
        context['strategy_quizzes'] = strategies_with_counts
        context['general_questions_count'] = general_count

    # مساهمات الطالبات + استقبال رفع مساهمة جديدة
    elif slug == 'contributions':
        if request.method == 'POST':
            contrib_title = request.POST.get('title', '').strip()
            student_name = request.POST.get('student_name', '').strip()
            description = request.POST.get('description', '').strip()
            uploaded_file = request.FILES.get('file')

            if contrib_title and description:
                Contribution.objects.create(
                    title=contrib_title,
                    student_name=student_name,
                    description=description,
                    file=uploaded_file,
                )
                messages.success(request, 'تم رفع مساهمتك بنجاح.')
                return redirect('contributions')
            else:
                messages.error(request, 'من فضلك أدخل عنوان المساهمة والوصف.')

        context['contributions'] = Contribution.objects.all()

    return render(request, 'core/section.html', context)


def strategy_quiz(request, pk):
    strategy = get_object_or_404(Strategy, pk=pk)
    questions = strategy.questions.all().order_by('created_at')
    return render(request, 'core/quiz_interactive.html', {
        'page_title': f'Quiz: {strategy.title}',
        'quiz_heading': strategy.title,
        'quiz_subtitle': 'Interactive questions for this strategy',
        'questions': questions,
    })


def general_quiz(request):
    questions = Question.objects.filter(strategy__isnull=True).order_by('created_at')
    return render(request, 'core/quiz_interactive.html', {
        'page_title': 'General Questions',
        'quiz_heading': 'General Questions',
        'quiz_subtitle': 'General course questions',
        'questions': questions,
    })


def strategy_detail(request, pk):
    strategy = get_object_or_404(Strategy, pk=pk)
    strategy_materials = strategy.materials.all().order_by('-created_at')
    return render(request, 'core/strategy_detail.html', {
        'page_title': strategy.title,
        'strategy': strategy,
        'strategy_materials': strategy_materials,
    })


# SEARCH ENGINE

def search(request):
    query = request.GET.get('q', '').strip()

    results = []

    if query:
        q = query

        # البحث في الصفحات الأساسية
        searchable_pages = [
            {
                'title': 'About',
                'description': 'معلومات عن منصة EDUVERSE وأهدافها التعليمية',
                'keywords': 'about eduverse المنصة التعريف الأهداف',
                'url_name': 'about',
            },
            {
                'title': 'Course Content',
                'description': 'محتوى مقرر طرق واستراتيجيات التدريس',
                'keywords': 'content course محتوى المقرر طرق التدريس',
                'url_name': 'content',
            },
            {
                'title': 'Our Teams',
                'description': 'الفرق المشاركة وأسماء الطالبات وأعمالهم',
                'keywords': 'teams الفرق الطالبات الأعضاء المشاريع',
                'url_name': 'teams',
            },
            {
                'title': 'Quizzes',
                'description': 'بنك الأسئلة والاختبارات التعليمية',
                'keywords': 'quizzes quiz أسئلة اختبار اختبارات بنك الأسئلة',
                'url_name': 'quizzes',
            },
            {
                'title': 'Contributions',
                'description': 'مساهمات الطالبات والملفات التعليمية',
                'keywords': 'contributions مساهمات ملفات مشاركات',
                'url_name': 'contributions',
            },
        ]

        for page in searchable_pages:
            searchable_text = (
                page['title'] + ' ' +
                page['description'] + ' ' +
                page['keywords']
            ).casefold()

            if q.casefold() in searchable_text:
                results.append({
                    'title': page['title'],
                    'description': page['description'],
                    'url': reverse(page['url_name']),
                })

        # البحث في محتوى المقرر
        first_strategy = Strategy.objects.order_by('created_at').first()
        materials = CourseMaterial.objects.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q)
        )

        for item in materials:
            target_url = reverse('strategy_detail', args=[first_strategy.pk]) if first_strategy else reverse('content')
            results.append({
                'title': item.title,
                'description': item.description,
                'url': target_url,
            })

        # البحث في الاستراتيجيات
        strategies = Strategy.objects.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(content__icontains=q)
        )

        for item in strategies:
            results.append({
                'title': item.title,
                'description': item.description,
                'url': reverse('strategy_detail', args=[item.pk]),
            })

        # البحث في الفرق
        teams = Team.objects.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(project_title__icontains=q)
        )

        for item in teams:
            results.append({
                'title': item.name,
                'description': item.project_title,
                'url': reverse('teams'),
            })

        # البحث في أعضاء الفرق
        members = TeamMember.objects.filter(
            Q(name__icontains=q) |
            Q(role__icontains=q)
        )

        for item in members:
            results.append({
                'title': item.name,
                'description': item.role,
                'url': reverse('teams'),
            })

        # البحث في الفيديوهات التعليمية
        videos = EducationalVideo.objects.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q)
        )

        for item in videos:
            results.append({
                'title': item.title,
                'description': item.description,
                'url': reverse('content'),
            })

        # البحث في بنك الأسئلة
        questions = Question.objects.filter(
            question_text__icontains=q
        )

        for item in questions:
            results.append({
                'title': item.question_text,
                'description': 'سؤال من بنك الأسئلة',
                'url': reverse('quizzes'),
            })

        # البحث في مساهمات الطالبات
        contributions = Contribution.objects.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(student_name__icontains=q)
        )

        for item in contributions:
            results.append({
                'title': item.title,
                'description': item.description,
                'url': reverse('contributions'),
            })

    return render(request, 'core/search_results.html', {
        'query': query,
        'results': results,
    })