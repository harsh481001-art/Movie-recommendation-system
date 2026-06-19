from django.shortcuts import render

def home(request):
    all_movies = [
        {
            "title": "3 Idiots",
            "genre": "Comedy",
            "rating": "8.4",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/d/df/3_idiots_poster.jpg"
        },
        {
            "title": "Inception",
            "genre": "Sci-Fi",
            "rating": "8.8",
            "img_url": "https://m.media-amazon.com/images/I/81p+xe8cbnL.jpg"
        },
        {
            "title": "Interstellar",
            "genre": "Sci-Fi",
            "rating": "8.7",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/b/bc/Interstellar_film_poster.jpg"
        },
        {
            "title": "Avengers",
            "genre": "Action",
            "rating": "8.4",
            "img_url": "https://m.media-amazon.com/images/I/81ExhpBEbHL.jpg"
        },
        {
            "title": "Dangal",
            "genre": "Drama",
            "rating": "8.3",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/9/99/Dangal_Poster.jpg"
        },
        {
            "title": "PK",
            "genre": "Comedy",
            "rating": "8.1",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/c/c3/PK_poster.jpg"
        },
        {
            "title": "Bahubali",
            "genre": "Action",
            "rating": "8.0",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/5/5f/Baahubali_The_Beginning_poster.jpg"
        },
        {
            "title": "Jawan",
            "genre": "Action",
            "rating": "7.0",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/3/39/Jawan_film_poster.jpg"
        },
        {
            "title": "baaghi 4",
            "genre": "Action",
            "rating": "8.3",
            "img_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR4zU7id2jjRUnlVBJymgMK8KrgD9ZmfOmrazs7ZbQWB2bdOU-HCJuich0&s=10"
        },
        {
            "title": "The Dark Knight",
            "genre": "Action",
            "rating": "9.0",
            "img_url": "https://i.etsystatic.com/19463182/r/il/9e869c/6215879584/il_fullxfull.6215879584_kdwx.jpg"
        },
        {
            "title": "Titanic",
            "genre": "Drama",
            "rating": "7.9",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/1/18/Titanic_%281997_film%29_poster.png"
        },
        {
            "title": "Avatar",
            "genre": "Sci-Fi",
            "rating": "7.9",
            "img_url": "https://upload.wikimedia.org/wikipedia/en/d/d6/Avatar_%282009_film%29_poster.jpg"
        },
    ]
    movies = all_movies

    if request.method == "POST":
        genre = request.POST.get("genre", "").lower()

        movies = [
            movie for movie in all_movies
            if movie["genre"].lower() == genre
        ]

    return render(request, "home.html", {"movies": movies})