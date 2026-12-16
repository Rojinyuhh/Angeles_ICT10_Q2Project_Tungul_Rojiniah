from pyscript import document

songs = {
    "Blinding Lights": {
        "artist": "The Weeknd",
        "album": "After Hours",
        "year": 2019,
        "length": "3:20",
    },
    "Levitating": {
        "artist": "Dua Lipa",
        "album": "Future Nostalgia",
        "year": 2020,
        "length": "3:23",
    },
    "Anti-Hero": {
        "artist": "Taylor Swift",
        "album": "Midnights",
        "year": 2022,
        "length": "3:20",
    },
    "Flowers": {
        "artist": "Miley Cyrus",
        "album": "Endless Summer Vacation",
        "year": 2023,
        "length": "3:20",
    },
    "Drivers License": {
        "artist": "Olivia Rodrigo",
        "album": "Sour",
        "year": 2021,
        "length": "4:02",
    },
    "Bad Guy": {
        "artist": "Billie Eilish",
        "album": "When We All Fall Asleep, Where Do We Go?",
        "year": 2019,
        "length": "3:14",
    },
    "Perfect": {
        "artist": "Ed Sheeran",
        "album": "Divide",
        "year": 2017,
        "length": "4:23",
    },
    "Uptown Funk": {
        "artist": "Mark Ronson featuring Bruno Mars",
        "album": "Uptown Special",
        "year": 2014,
        "length": "4:30",
    },
    "Someone You Loved": {
        "artist": "Lewis Capaldi",
        "album": "Divinely Uninspired to a Hellish Extent",
        "year": 2018,
        "length": "3:02",
    },
    "Flowers": {
        "artist": "aespa",
        "album": "Whiplash",
        "year": 2024,
        "length": "3:11",
    },
    "Roxanne": {
        "artist": "Chase Atlantic",
        "album": "Nostalgia",
        "year": 2015,
        "length": "3:52",
    },
    "Paradise": {
        "artist": "Chase Atlantic",
        "album": "Paradise",
        "year": 2016,
        "length": "4:16",
    },
    "Growl": {
        "artist": "EXO",
        "album": "XOXO (Repackage)",
        "year": 2013,
        "length": "3:27",
    },
    "The Eve": {
        "artist": "EXO",
        "album": "The War",
        "year": 2017,
        "length": "3:19",
    },
    "Taste Back": {
        "artist": "Harry Styles",
        "album": "Kiss All the Time. Disco, Occasionally.",
        "year": 2026,
        "length": "3:42",
    },
    "Coming Up Roses": {
        "artist": "Harry Styles",
        "album": "Kiss All the Time. Disco, Occasionally.",
        "year": 2026,
        "length": "4:09",
    }
}

document.getElementById("help").innerHTML = "Try: " + ", ".join(songs) #shows the song titles under the button

def find_song(e):
    title = document.getElementById("song_name").value.strip().title()

    result = document.getElementById("result")
    result.style.display = "block"

    if title == "":
        result.innerHTML = '<p class="not-found> Please enter a song title first.</p>'
    elif title in songs:
        info = songs[title]

        result.innerHTML = f"""
            <p class="card-top">NOW PLAYING</p>
            <h2>{title}</h2>
            <p class="artist">{info["artist"]}</p>
            <div class="details">
                <div class="detail-row"><span class="label">Album</span><span class="value">{info["album"]}</span></div>
                <div class="detail-row"><span class="label">Year Released</span><span class="value">{info["year"]}</span></div>
                <div class="detail-row"><span class="label">Length</span><span class="value">{info["length"]}</span></div>
             </div>
        """
    else:
        result.innerHTML = f'<p class="not-found"> Sorry, "{title}" is not in our song list.</p>'