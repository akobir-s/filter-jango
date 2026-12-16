from django.shortcuts import render, redirect, get_object_or_404
from .models import Genre, Movie
from django.db.models import Count, Min, Max, Avg
from django.contrib.auth.decorators import login_required

def list_movie(request):
    genres = Genre.objects.all()
    movies = Movie.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        movies = movies.filter(title__icontains=q)

    genre = request.GET.get('genre_id', '')
    print(genre, 'genre====')
    if genre.isdigit():  
        genre = int(genre)
        movies = movies.filter(genre__id = genre)

    from_year = request.GET.get('from_year') #2001 
    if from_year:
        movies = movies.filter(year__gte = from_year)
    
    to_year = request.GET.get('to_year') #2022 
    if to_year:
        movies = movies.filter(year__lte = to_year)

    if request.GET.get('for_kids'):
        movies = movies.filter(for_kids = True)

    order = request.GET.get('order')
    if order=='rating':
        movies = movies.order_by('-rating')
    elif order=='year':
        movies = movies.order_by('-year')

    stats = movies.aggregate(count=Count('id'), mx_rating=Max('rating'), avg_duration=Avg('duration'))
    print(stats, '------------')

    # select count(id), max(rating) from movies 

    stats_genre = genres.annotate(count=Count('movies__id'))
    for s in stats_genre:
        print(f'{s.name} --> {s.count}')

    # select count(m.id) from genres as g 
    # join movies as m on m.genre_id = g.id
    # group by g.id, g.name
    print(stats_genre, '------------')

    
    return render(request, 'list.html', {'movies': movies, 'genres': genres, 'selected_genre':genre})


@login_required
def create_movie(request):
    genres = Genre.objects.all()
    if request.method == 'POST':
        Movie.objects.create(
            title = request.POST.get('title'),
            genre_id = request.POST.get('genre_id'),
            year = request.POST.get('year'),
            rating = request.POST.get('rating'),
            duration = request.POST.get('duration'),
            poster = request.FILES.get('poster'),
            for_kids = request.POST.get('for_kids')=='on', 
        )
        return redirect('list_movie')

    return render(request, 'form.html', {'title': 'Create Movie', 'genres': genres})



def update_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    genres = Genre.objects.all()
    if request.method == 'POST':
       
        movie.title = request.POST.get('title')
        movie.genre__id = request.POST.get('genre_id')
        movie.year = request.POST.get('year')
        movie.rating = request.POST.get('rating')
        movie.duration = request.POST.get('duration')
        movie.for_kids = request.POST.get('for_kids')=='on'
        if request.FILES.get('poster'):
            movie.poster = request.FILES.get('poster')
        movie.save()
        return redirect('list_movie')

    return render(request, 'form.html', {'title': 'Update Movie',
                                         'genres': genres, 'movie': movie})

def delete_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('list_movie')
    return render(request, 'delete.html', {'movie': movie})

def detail_genre(request, pk):
    genre = get_object_or_404(Genre, pk=pk)
    genre_movies = genre.movies.all()

    return render(request, 'genre_detail.html', {'genre': genre, 'genre_movies': genre_movies })