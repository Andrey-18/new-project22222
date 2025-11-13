from django.shortcuts import render
from .models import Photo, Category


def portfolio(request):
    categories = Category.objects.all()
    category_slug = request.GET.get('category')

    if category_slug:
        photos = Photo.objects.filter(category__slug=category_slug)
        active_category = Category.objects.get(slug=category_slug)
    else:
        photos = Photo.objects.all()
        active_category = None

    # Группируем фото по категориям для отображения
    photos_by_category = {}
    for category in categories:
        category_photos = Photo.objects.filter(category=category)
        if category_photos:
            photos_by_category[category] = category_photos

    return render(request, 'portfolio.html', {
        'photos': photos,
        'categories': categories,
        'active_category': category_slug,
        'photos_by_category': photos_by_category
    })


def index(request):
    featured_photo = Photo.objects.filter(is_featured=True).first()
    categories = Category.objects.all()[:3]

    return render(request, 'index.html', {
        'featured_photo': featured_photo,
        'categories': categories
    })


def services(request):
    return render(request, 'services.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')