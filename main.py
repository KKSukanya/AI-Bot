import webbrowser

# Greet the user
print("Hello! I am WebBot.")
print("I can open a website for you.")

# Ask for website name
print("Enter the website name (example: google, youtube, github):")
site = input().lower()

# Convert to valid URL
url = "https://www." + site + ".com"

# Show the final URL
print("Opening:", url)

# Open in default browser
webbrowser.open(url)

# End message
print("The website has been opened in your browser.")