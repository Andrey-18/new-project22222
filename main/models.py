from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    slug = models.SlugField(unique=True, verbose_name="URL-адрес")
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Photo(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название фотографии")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    image = models.ImageField(upload_to='portfolio/', verbose_name="Фотография")
    description = models.TextField(blank=True, verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    is_featured = models.BooleanField(default=False, verbose_name="Показать на главной")
    order = models.IntegerField(default=0, verbose_name="Порядок отображения")

    class Meta:
        verbose_name = "Фотография"
        verbose_name_plural = "Фотографии"
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class Service(models.Model):
    SERVICE_TYPES = [
        ('individual', 'Индивидуальная съемка'),
        ('wedding', 'Свадебная съемка'),
        ('family', 'Семейная съемка'),
        ('lovestory', 'Love Story'),
        ('pregnancy', 'Съемка беременности'),
        ('business', 'Деловой портрет'),
    ]

    name = models.CharField(max_length=200, choices=SERVICE_TYPES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    features = models.TextField(help_text="Каждая особенность с новой строки")
    is_popular = models.BooleanField(default=False)
    icon = models.CharField(max_length=10, default='📸')  # Эмодзи для иконки

    def __str__(self):
        return self.get_name_display()

    def get_features_list(self):
        return [feature.strip() for feature in self.features.split('\n') if feature.strip()]