from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.section, {'slug': 'about'}, name='about'),
    path('content/', views.section, {'slug': 'content'}, name='content'),
    path('content/strategy/<int:pk>/', views.strategy_detail, name='strategy_detail'),
    path('teams/', views.section, {'slug': 'teams'}, name='teams'),
    path('quizzes/', views.section, {'slug': 'quizzes'}, name='quizzes'),
    path('contributions/', views.section, {'slug': 'contributions'}, name='contributions'),
    path('search/', views.search, name='search'),
    path('quizzes/strategy/<int:pk>/', views.strategy_quiz, name='strategy_quiz'),
    path('quizzes/general/', views.general_quiz, name='general_quiz'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)