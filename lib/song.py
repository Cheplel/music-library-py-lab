from turtle import title


class Song:
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}



    def __init__(self, name, artist, genre):
        self.name = name
        Song.count += 1
        Song.genres.add(genre)
        Song.artists.add(artist)
        Song.genre_count[genre] = Song.genre_count.get(genre, 0) + 1
        Song.artist_count[artist] = Song.artist_count.get(artist, 0) + 1
        self.artist = artist
        self.genre = genre

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        cls.genres.add(genre)

    @classmethod
    def add_to_artists(cls, artist):
        cls.artists.add(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1

    def __str__(self):
        return f"{self.name} by {self.artist} ({self.genre})"

my_song = Song("Shape of You", "Ed Sheeran", "Pop")
print(my_song)
my_song2 = Song("Blinding Lights", "The Weeknd", "R&B")
print(my_song2) 
my_song3 = Song("Bohemian Rhapsody", "Queen", "Rock")
print(my_song3)
my_song4 = Song("Billie Jean", "Michael Jackson", "Pop")
print(my_song4)
my_song5 = Song("Smells Like Teen Spirit", "Nirvana", "Rock")
print(my_song5)
my_song6 = Song("Uptown Funk", "Mark Ronson ft. Bruno Mars", "Funk")
print(my_song6)
my_song7 = Song("Rolling in the Deep", "Adele", "Soul")
print(my_song7)
my_song8 = Song("Thinking Out Loud", "Ed Sheeran", "Pop")
print(my_song8)

print(f"Total songs: {Song.count}")
print(f"Unique genres: {Song.genres}")
print(f"Unique artists: {Song.artists}")

find_artist = "Ed Sheeran"
if find_artist in Song.artist_count:
    print(f"{find_artist} has {Song.artist_count[find_artist]} song(s) in the library.")
else:    print(f"{find_artist} has no songs in the library.")

find_genre = "Rock"
if find_genre in Song.genre_count:
    print(f"There are {Song.genre_count[find_genre]} song(s) in the {find_genre} genre.")
else:    print(f"There are no songs in the {find_genre} genre.")