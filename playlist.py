from pyscript import document

pop = {"Blinding Lights - The Weeknd", "Levitating - Dua Lipa", "Getaway Car - Taylor Swift", "Flowers - Miley Cyrus", "Espresso - Sabrina Carpenter", "brand new chanel$ - Slayyyter"}
kpop = {"Flowers - Aespa", "Super Shy - NewJeans", "Pink Venom - Blackpink", "The Eve - Exo", "Love Dive - IVE", "Love Options - BESTie"}
ballads = {"Perfect - Ed Sheeran", "All Of Me - John Legend", "Drivers License - Olivia Rodrigo", "Someone You Loved - Lewis Capaldi", "Photograph - Ed Sheeran"}

new_songs = set() #for ever song added it needs to be remembered

def add_song(e):

    song_title = document.getElementById("song_title").value.strip()
    artist = document.getElementById("artist").value.strip()
    song = f"{song_title} - {artist}" #song and artist together

    playlist = pop | kpop | ballads | {song} #everthing inside the sets plus the song added

    song_list = "<br>".join(sorted(playlist)) #this is for the result part

    document.getElementById("result").innerHTML = f"""
        <h2>Festival Playlist</h2>
        <p>{song_list}</p>
        <h3>Total Songs: {len(playlist)}</h3>
    """

    document.getElementById("song_title").value = ""
    document.getElementById("artist").value = ""
