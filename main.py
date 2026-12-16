from pyscript import document

lineup = [
    "Taylor Swift"
    "Olivia Rodrigo",
    "Dua Lipa",
    "Billie Eilish",
    "Ed Sheeran",
    "Bruno Mars",
    "Miley Cyrus",
    "Ariana Grande",
    "Harry Styles",
    "Sabrina Carpenter",
    "Lady Gaga",
    "Shawn Mendes",
    "Lewis Capaldi",
    "Doja Cat",
    "Sam Smith",
    "Chase Atlantic",
    "Zara Larsson"
]

def check_artist(e):
    first_name = document.getElementById("first_name").value.strip().title()
    last_name = document.getElementById("last_name").value.strip().title()

    artist_name = first_name + " " + last_name

    result = document.getElementById("result")
    message = document.getElementById("message")

    result.style.display = "block"

    if artist_name in lineup:
        message.innerHTML = f"Yes! {artist_name} is performing at Coachella. See you in the desert!"
    else:
        message.innerHTML = f"Sorry, {artist_name} is not in this year's lineup."
