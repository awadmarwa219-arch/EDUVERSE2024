from django.db import models


# 1. محتوى المقرر
class CourseMaterial(models.Model):
    strategy = models.ForeignKey(
        'Strategy',
        on_delete=models.CASCADE,
        related_name='materials',
        null=True,
        blank=True,
        verbose_name="الاستراتيجية المرتبطة"
    )
    title = models.CharField(max_length=255, verbose_name="عنوان المحتوى")
    description = models.TextField(blank=True, verbose_name="الوصف")
    file = models.FileField(
        upload_to='materials/',
        blank=True,
        null=True,
        verbose_name="ملف المحاضرة"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "محتوى المقرر"
        verbose_name_plural = "محتوى المقرر"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# 2. استراتيجيات التدريس
class Strategy(models.Model):
    title = models.CharField(max_length=200, verbose_name="اسم الاستراتيجية")
    description = models.TextField(blank=True, verbose_name="نبذة عن الاستراتيجية")
    content = models.TextField(verbose_name="الشرح التفصيلي")
    image = models.ImageField(
        upload_to='strategies/',
        blank=True,
        null=True,
        verbose_name="صورة الاستراتيجية"
    )
    video_url = models.URLField(
        blank=True,
        verbose_name="رابط فيديو الشرح"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "استراتيجية تدريس"
        verbose_name_plural = "استراتيجيات التدريس"
        ordering = ['title']

    def __str__(self):
        return self.title


# 3. الفرق المشاركة
class Team(models.Model):
    image = models.ImageField(upload_to='teams/', blank=True, null=True)
    name = models.CharField(max_length=200, verbose_name="اسم الفريق")
    description = models.TextField(blank=True, verbose_name="وصف الفريق")
    project_title = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="عنوان المشروع"
    )

    class Meta:
        verbose_name = "فريق"
        verbose_name_plural = "الفرق المشاركة"

    def __str__(self):
        return self.name


# 4. أعضاء الفرق
class TeamMember(models.Model):
    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='members',
        verbose_name="الفريق"
    )
    name = models.CharField(max_length=150, verbose_name="اسم العضوة")
    role = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="الدور في الفريق"
    )

    class Meta:
        verbose_name = "عضوة فريق"
        verbose_name_plural = "أعضاء الفرق"

    def __str__(self):
        return self.name


# 5. الفيديوهات التعليمية
class EducationalVideo(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان الفيديو")
    description = models.TextField(blank=True, verbose_name="الوصف")
    video_url = models.URLField(verbose_name="رابط الفيديو")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "فيديو تعليمي"
        verbose_name_plural = "الفيديوهات التعليمية"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# 6. بنك الأسئلة
class Question(models.Model):

    QUESTION_TYPES = [
        ('mcq', 'اختيار من متعدد'),
        ('true_false', 'صح أو خطأ'),
        ('essay', 'سؤال مقالي'),
    ]

    question_text = models.TextField(verbose_name="نص السؤال")
    strategy = models.ForeignKey(
        Strategy,
        on_delete=models.CASCADE,
        related_name='questions',
        null=True,
        blank=True,
        verbose_name="الاستراتيجية المرتبطة"
    )

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES,
        default='mcq',
        verbose_name="نوع السؤال"
    )

    option_a = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="الاختيار الأول"
    )
    option_b = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="الاختيار الثاني"
    )
    option_c = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="الاختيار الثالث"
    )
    option_d = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="الاختيار الرابع"
    )

    correct_answer = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="الإجابة الصحيحة"
    )
    explanation = models.TextField(
        blank=True,
        verbose_name="تفسير الإجابة"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "سؤال"
        verbose_name_plural = "بنك الأسئلة"
        ordering = ['-created_at']

    def __str__(self):
        return self.question_text[:70]


# 7. مساهمات الطالبات
class Contribution(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان المشاركة")
    description = models.TextField(verbose_name="وصف المشاركة")
    student_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="اسم الطالبة"
    )
    file = models.FileField(
        upload_to='contributions/',
        blank=True,
        null=True,
        verbose_name="الملف المرفق"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "مساهمة"
        verbose_name_plural = "مساهمات الطالبات"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# مواقع أو ملفات مستخدمة أثناء شرح الاستراتيجية
class StrategyResource(models.Model):
    RESOURCE_TYPES = [
        ('link', 'رابط موقع'),
        ('file', 'ملف مرفق'),
    ]

    strategy = models.ForeignKey(
        Strategy,
        on_delete=models.CASCADE,
        related_name='resources',
        verbose_name="الاستراتيجية"
    )
    resource_type = models.CharField(
        max_length=10,
        choices=RESOURCE_TYPES,
        default='link',
        verbose_name="النوع"
    )
    title = models.CharField(
        max_length=200,
        verbose_name="اسم الموقع أو الملف"
    )
    url = models.URLField(
        blank=True,
        null=True,
        verbose_name="رابط الموقع"
    )
    file = models.FileField(
        upload_to='strategy_resources/',
        blank=True,
        null=True,
        verbose_name="الملف المرفق"
    )
    description = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="نبذة بسيطة"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "مورد شرح الاستراتيجية"
        verbose_name_plural = "موارد شرح الاستراتيجيات"
        ordering = ['created_at']

    def __str__(self):
        return f"{self.strategy.title} - {self.title}"