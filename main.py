from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import random

app = FastAPI()

movies_by_mood = {
    "happy": [
        "The Secret Life of Walter Mitty", "Paddington 2", "Zindagi Na Milegi Dobara",
        "La La Land", "Sing Street", "Chef", "The Grand Budapest Hotel",
        "Little Miss Sunshine", "Amélie", "Ratatouille"
    ],
    "sad": [
        "The Pursuit of Happyness", "Grave of the Fireflies", "Blue Valentine",
        "Manchester by the Sea", "Requiem for a Dream", "Schindler's List",
        "Eternal Sunshine of the Spotless Mind", "Her", "Marley & Me", "Atonement"
    ],
    "romantic": [
        "The Notebook", "Before Sunrise", "Yeh Jawaani Hai Deewani",
        "Pride & Prejudice", "Crazy Rich Asians", "About Time",
        "500 Days of Summer", "Hitch", "When Harry Met Sally", "La La Land"
    ],
    "excited": [
        "Top Gun: Maverick", "Avengers: Endgame", "Fast & Furious",
        "Mission: Impossible – Fallout", "John Wick", "The Dark Knight",
        "Mad Max: Fury Road", "Speed Racer", "Edge of Tomorrow", "Dunkirk"
    ],
    "relaxed": [
        "Chef", "Julie & Julia", "The Hundred-Foot Journey",
        "Midnight in Paris", "The Secret Garden", "Into the Wild",
        "Eat Pray Love", "Stand by Me", "My Neighbor Totoro", "Spirited Away"
    ],
    "bored": [
        "Inception", "Interstellar", "The Matrix",
        "Gone Girl", "Knives Out", "Parasite",
        "Get Out", "The Usual Suspects", "Shutter Island", "Memento"
    ],
    "angry": [
        "John Wick", "Gladiator", "Kill Bill",
        "Django Unchained", "Oldboy", "Fury",
        "Training Day", "American History X", "Fight Club", "Joker"
    ],
    "nostalgic": [
        "The Goonies", "Stand by Me", "Back to the Future",
        "Home Alone", "Forrest Gump", "E.T.", "Hook",
        "The Sandlot", "Toy Story", "Grease"
    ],
    "anxious": [
        "A Beautiful Mind", "The King's Speech", "Silver Linings Playbook",
        "Good Will Hunting", "Cast Away", "127 Hours",
        "The Martian", "Uncut Gems", "Whiplash", "Black Swan"
    ],
    "adventurous": [
        "Indiana Jones", "Pirates of the Caribbean", "The Hobbit",
        "Jumanji", "National Treasure", "The Mummy",
        "Jungle Cruise", "Kong: Skull Island", "Uncharted", "Romancing the Stone"
    ],
    "comedy": [
        "Superbad", "Andaz Apna Apna", "The Hangover",
        "Bridesmaids", "Game Night", "Step Brothers",
        "Anchorman", "The Grand Budapest Hotel", "Dumb and Dumber", "Borat"
    ],
    "thriller": [
        "Gone Girl", "Drishyam", "Prisoners",
        "Zodiac", "Se7en", "Parasite",
        "Knives Out", "The Silence of the Lambs", "No Country for Old Men", "Oldboy"
    ],
}

movies_by_genre = {
    "action": [
        "Mad Max: Fury Road", "Die Hard", "The Dark Knight",
        "John Wick", "Gladiator", "Top Gun: Maverick",
        "Mission: Impossible – Fallout", "Avengers: Endgame", "Heat", "Speed"
    ],
    "horror": [
        "The Conjuring", "A Quiet Place", "It",
        "Get Out", "Hereditary", "The Shining",
        "Us", "Midsommar", "The Babadook", "Sinister"
    ],
    "romance": [
        "Titanic", "The Fault in Our Stars", "Pride and Prejudice",
        "Crazy Rich Asians", "The Notebook", "About Time",
        "Before Sunrise", "La La Land", "Atonement", "500 Days of Summer"
    ],
    "sci-fi": [
        "Interstellar", "The Matrix", "Blade Runner 2049",
        "Arrival", "Ex Machina", "Inception",
        "Edge of Tomorrow", "Dune", "Contact", "Moon"
    ],
    "animation": [
        "Spirited Away", "The Lion King", "Up",
        "WALL-E", "Coco", "Spider-Man: Into the Spider-Verse",
        "Toy Story", "Zootopia", "Ratatouille", "Moana"
    ],
    "drama": [
        "The Shawshank Redemption", "Forrest Gump", "Schindler's List",
        "The Godfather", "12 Angry Men", "Good Will Hunting",
        "A Beautiful Mind", "Parasite", "Whiplash", "Manchester by the Sea"
    ],
    "comedy": [
        "The Hangover", "Superbad", "Bridesmaids",
        "Game Night", "Knives Out", "Step Brothers",
        "Anchorman", "Dumb and Dumber", "Borat", "The Grand Budapest Hotel"
    ],
    "thriller": [
        "Gone Girl", "Se7en", "Prisoners",
        "Zodiac", "No Country for Old Men", "The Silence of the Lambs",
        "Shutter Island", "Parasite", "Oldboy", "The Usual Suspects"
    ],
    "mystery": [
        "Knives Out", "Memento", "The Prestige",
        "Gone Girl", "Zodiac", "Murder on the Orient Express",
        "The Da Vinci Code", "L.A. Confidential", "Mystic River", "Prisoners"
    ],
    "fantasy": [
        "The Lord of the Rings", "Harry Potter", "The Hobbit",
        "Pan's Labyrinth", "Princess Mononoke", "Stardust",
        "The Princess Bride", "Willow", "The NeverEnding Story", "Labyrinth"
    ],
    "adventure": [
        "Indiana Jones", "The Goonies", "Jumanji",
        "National Treasure", "Pirates of the Caribbean", "The Mummy",
        "Uncharted", "Romancing the Stone", "King Solomon's Mines", "Jungle Cruise"
    ],
    "biographical": [
        "The Social Network", "Bohemian Rhapsody", "The Theory of Everything",
        "Lincoln", "Selma", "Rocketman",
        "I, Tonya", "Steve Jobs", "Frida", "Ali"
    ],
    "crime": [
        "The Godfather", "Goodfellas", "Pulp Fiction",
        "Heat", "Scarface", "Training Day",
        "The Departed", "No Country for Old Men", "City of God", "Catch Me If You Can"
    ],
    "war": [
        "Saving Private Ryan", "Dunkirk", "1917",
        "Schindler's List", "Hacksaw Ridge", "Full Metal Jacket",
        "Apocalypse Now", "The Thin Red Line", "Letters from Iwo Jima", "Fury"
    ],
    "documentary": [
        "Free Solo", "March of the Penguins", "Blackfish",
        "Amy", "Won't You Be My Neighbor?", "The Act of Killing",
        "13th", "Searching for Sugar Man", "Jiro Dreams of Sushi", "Making a Murderer"
    ],
    "musical": [
        "La La Land", "The Greatest Showman", "Mamma Mia!",
        "Chicago", "Moulin Rouge!", "Into the Woods",
        "Les Misérables", "Grease", "Bohemian Rhapsody", "Rocketman"
    ],
    "superhero": [
        "The Dark Knight", "Avengers: Endgame", "Spider-Man: No Way Home",
        "Black Panther", "Iron Man", "Logan",
        "Guardians of the Galaxy", "Doctor Strange", "Thor: Ragnarok", "Shazam!"
    ],
    "family": [
        "The Lion King", "Home Alone", "Toy Story",
        "E.T.", "Paddington 2", "Matilda",
        "Coco", "Inside Out", "The Incredibles", "Moana"
    ],
    "western": [
        "The Good, the Bad and the Ugly", "Django Unchained", "True Grit",
        "Tombstone", "Unforgiven", "Once Upon a Time in the West",
        "Butch Cassidy and the Sundance Kid", "3:10 to Yuma", "The Hateful Eight", "Silverado"
    ],
    "sports": [
        "Rocky", "Remember the Titans", "Moneyball",
        "The Blind Side", "Cool Runnings", "Rudy",
        "Ford v Ferrari", "Creed", "Miracle", "Million Dollar Baby"
    ],
}

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Movie Recommender</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #0f0f1a;
            color: #eee;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }
        h1 {
            font-size: 2rem;
            margin-bottom: 6px;
            color: #f5c518;
        }
        p.subtitle {
            color: #aaa;
            margin-bottom: 32px;
            font-size: 0.95rem;
        }
        .card {
            background: #1a1a2e;
            border-radius: 16px;
            padding: 32px;
            width: 100%;
            max-width: 480px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.5);
        }
        label {
            display: block;
            margin-bottom: 6px;
            font-size: 0.85rem;
            color: #f5c518;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        select {
            width: 100%;
            padding: 12px 16px;
            border-radius: 8px;
            border: 1px solid #333;
            background: #0f0f1a;
            color: #eee;
            font-size: 1rem;
            margin-bottom: 20px;
            appearance: none;
            cursor: pointer;
        }
        select:focus { outline: 2px solid #f5c518; }
        button {
            width: 100%;
            padding: 14px;
            background: #f5c518;
            color: #0f0f1a;
            font-size: 1rem;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: opacity 0.2s;
        }
        button:hover { opacity: 0.85; }
        .result {
            margin-top: 24px;
            padding: 20px;
            background: #0f0f1a;
            border-radius: 10px;
            border-left: 4px solid #f5c518;
            display: none;
        }
        .result .label { font-size: 0.75rem; color: #aaa; margin-bottom: 6px; }
        .result .movie { font-size: 1.3rem; font-weight: bold; color: #f5c518; }
        .error { border-left-color: #e74c3c; }
        .error .movie { color: #e74c3c; }
    </style>
</head>
<body>
    <h1>🎬 Movie Recommender</h1>
    <p class="subtitle">Tell us your mood and favourite genre — we'll pick a movie for you.</p>
    <div class="card">
        <label for="mood">Your Mood</label>
        <select id="mood">
            <option value="happy">😄 Happy</option>
            <option value="sad">😢 Sad</option>
            <option value="romantic">❤️ Romantic</option>
            <option value="excited">⚡ Excited</option>
            <option value="relaxed">😌 Relaxed</option>
            <option value="bored">😑 Bored</option>
            <option value="angry">😠 Angry</option>
            <option value="nostalgic">🕰️ Nostalgic</option>
            <option value="anxious">😰 Anxious</option>
            <option value="adventurous">🧭 Adventurous</option>
            <option value="comedy">😂 Funny</option>
            <option value="thriller">😱 Thrilled</option>
        </select>

        <label for="genre">Preferred Genre</label>
        <select id="genre">
            <option value="action">🔥 Action</option>
            <option value="horror">👻 Horror</option>
            <option value="romance">💞 Romance</option>
            <option value="sci-fi">🚀 Sci-Fi</option>
            <option value="animation">🎨 Animation</option>
            <option value="drama">🎭 Drama</option>
            <option value="comedy">😂 Comedy</option>
            <option value="thriller">🔪 Thriller</option>
            <option value="mystery">🕵️ Mystery</option>
            <option value="fantasy">🧙 Fantasy</option>
            <option value="adventure">🗺️ Adventure</option>
            <option value="biographical">📖 Biographical</option>
            <option value="crime">🕶️ Crime</option>
            <option value="war">⚔️ War</option>
            <option value="documentary">🎥 Documentary</option>
            <option value="musical">🎵 Musical</option>
            <option value="superhero">🦸 Superhero</option>
            <option value="family">👨‍👩‍👧 Family</option>
            <option value="western">🤠 Western</option>
            <option value="sports">🏆 Sports</option>
        </select>

        <button onclick="getRecommendation()">Recommend a Movie</button>

        <div class="result" id="result">
            <div class="label">We recommend</div>
            <div class="movie" id="movie-title"></div>
        </div>
    </div>

    <script>
        async function getRecommendation() {
            const mood = document.getElementById('mood').value;
            const genre = document.getElementById('genre').value;
            const resultDiv = document.getElementById('result');
            const titleDiv = document.getElementById('movie-title');

            resultDiv.style.display = 'block';
            resultDiv.className = 'result';
            titleDiv.textContent = 'Finding a movie...';

            try {
                const res = await fetch('/recommend', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ mood, genre })
                });
                const data = await res.json();
                titleDiv.textContent = data.recommendation;
            } catch (e) {
                resultDiv.className = 'result error';
                titleDiv.textContent = 'Something went wrong. Please try again.';
            }
        }
    </script>
</body>
</html>
"""

class UserPreferences(BaseModel):
    mood: str
    genre: str

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML_PAGE

@app.post("/recommend")
def recommend_movie(data: UserPreferences):
    mood = data.mood.lower()
    genre = data.genre.lower()

    recommendations = []

    if mood in movies_by_mood:
        recommendations += movies_by_mood[mood]

    if genre in movies_by_genre:
        recommendations += movies_by_genre[genre]

    if not recommendations:
        return {"recommendation": "No match found. Try a different mood or genre."}

    return {"recommendation": random.choice(list(set(recommendations)))}
