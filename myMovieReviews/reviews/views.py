from django.shortcuts import render
from .models import Review, Director
def review_list(request):
    reviews = Review.objects.all()

    reviews = Review.objects.all()

    search = request.GET.get('search', '')

    if search:
        reviews = reviews.filter(title__contains=search)

    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')

    if genre:
        reviews = reviews.filter(genre=genre)

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'runtime':
        reviews = reviews.order_by('runtime')
    else:
        reviews = reviews.order_by('title')

    context = {
    'reviews': reviews,
    'genres': Review.GENRE_CHOICES,
    'sort': sort,
    'genre': genre,
    'search': search,
    }

    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = Review.objects.get(pk=pk)

    hours = review.runtime // 60
    minutes = review.runtime % 60

    context = {
        'review': review,
        'hours': hours,
        'minutes': minutes
    }

    return render(request, 'reviews/review_detail.html', context)


def director_detail(request, pk):
    director = Director.objects.get(pk=pk)
    reviews = director.reviews.all()

    context = {
        'director': director,
        'reviews': reviews
    }

    return render(request, 'reviews/director_detail.html', context)