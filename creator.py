from pyscript import document

creator = {
    "name": "Rojiniah Tungul",
    "section": "Ruby",
    "photo": "images/me.JPG",
    "about": "Hi! I'm a Grade 10 student and the creator of this website. ",
    "interests": ["Working out", "Volleyball", "Music"],
    "dream": "To become successful and contented.",
    "quote": "Why have a sugar daddy when you have a rich daddy",
    "quote_by": "Rojiniah Canlas Tungul",
}

def make_list(items):
    # turns a the list into HTML bullet points
    bullets = ""
    for item in items:
        bullets += f"<li>{item}</li>"
    return f"<ul>{bullets}</ul>"


document.getElementById("profile").innerHTML = f"""
    <div class="profile-top">
        <img class="avatar" src="{creator["photo"]}" alt="Photo of {creator["name"]}">
        <h2>{creator["name"]}</h2>
        <p>{creator["section"]}</p>
    </div>

    <div class="section">
        <h4>ABOUT ME</h4>
        <p>{creator["about"]}</p>
    </div>

    <div class="section">
        <h4>INTERESTS</h4>
        {make_list(creator["interests"])}
    </div>

    <div class="section">
        <h4>MY DREAM</h4>
        <p>{creator["dream"]}</p>
    </div>
"""

def show_quote(e):
    quote = document.getElementById("quote")
    quote.innerHTML = f'"{creator["quote"]}"<br><small>&mdash; {creator["quote_by"]}</small>'
    quote.style.display = "block"
