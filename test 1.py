import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageSequence
import datetime
import pygame
import os
import webview
import random
import sys
# Initialize pygame
pygame.init()
# Initialize pygame mixer for sound
pygame.mixer.init()

# Load the "tut tut" sound
tut_sound_path = "C:/Users/ELY/Downloads/morse-258257.mp3"
assert os.path.exists(tut_sound_path), "Sound file not found!"
tut_sound = pygame.mixer.Sound(tut_sound_path)
tut_sound.set_volume(0.05)


# Function for fade-in effect
def fade_in(window, step=0.05):
    alpha = window.attributes("-alpha")
    if alpha < 1.0:
        alpha += step
        window.attributes("-alpha", alpha)
        window.after(50, fade_in, window, step)

# Function for fade-out effect
def fade_out(window, step=0.05):
    alpha = window.attributes("-alpha")
    if alpha > 0.0:
        alpha -= step
        window.attributes("-alpha", alpha)
        window.after(50, fade_out, window, step)
    else:
        if window == root:  # Check if it's the main window
            pygame.mixer.music.stop()
            pygame.mixer.stop()# Stop background music
            pygame.mixer.quit()
        window.destroy()
def on_closing():
    sys.exit(0)
# Function to show a specific frame
def show_frame(frame):
    frame.tkraise()

# Function for typing animation with "tut tut" sound
def type_text(text, label, index=0):
    if index < len(text):
        current_text = text[:index + 1]
        label.config(text=current_text)
        tut_sound.play()
        root.after(50, type_text, text, label, index + 1)  # Adjusted for faster typing (50 ms delay)
    else:
        pygame.mixer.Sound.stop(tut_sound)

# Main application setup
root = tk.Tk()
root.title("Interactive Assistant")

# Make window full screen
root.state("zoomed")
root.config(bg="black")
root.attributes("-alpha", 0.0)
fade_in(root)

# Get current season
def get_season(month, day):
    if (2 <= month <= 3) or (4 <= month <= 5) or (month == 6 and day <= 20):
        return "Spring"
    elif (month == 6 and day >= 21) or (7 <= month <= 8) or (month == 9 and day <= 22):
        return "Summer"
    elif (month == 6 and day >= 1) or (7 <= month <= 9):
        return "Rainy Season"
    else:
        return "Winter"

# Get today's date
today = datetime.date.today()
month = today.month
day = today.day

# Determine the season
season = get_season(month, day)

# Dictionary to map season to background GIF
season_backgrounds = {
    "Spring": "C:/Users/ELY/Downloads/giphy.gif",
    "Summer": "C:/Users/ELY/Downloads/Animated heartstab.gif",
    "Rainy Season": "C:/Users/ELY/Downloads/Animated-rain-storm-with-fall-colors-at-lake.gif",
    "Winter": "C:/Users/ELY/Downloads/winter-48-3.gif"
}

# Set background gif based on season
gif_path = season_backgrounds.get(season, "C:/Users/ELY/Downloads/pixil-gif-drawing (1).gif")

seasonal_audio = {
    "Spring": "C:/Users/ELY/Downloads/bird-sounds-in-the-forest-223177.mp3",
    "Summer": "C:/Users/ELY/Downloads/merged_audio_layered.mp3",
    "Rainy Season": "C:/Users/ELY/Downloads/calming-rain-257596.mp3",
    "Winter": "C:/Users/ELY/Downloads/merged_audio.mp3"
}

# Function to start seasonal audio
def start_seasonal_audio(season):
    # Load the seasonal audio file
    audio_path = seasonal_audio.get(season)
    assert audio_path and os.path.exists(audio_path), f"Audio for {season} not found!"

    # Set up background music (looped)
    pygame.mixer.music.load(audio_path)
    pygame.mixer.music.set_volume(0.9)
    pygame.mixer.music.play(loops=-1, start=0.0)

    # Set up periodic sound effects using the same audio file
    seasonal_effect = pygame.mixer.Sound(audio_path)
    seasonal_effect.set_volume(0.9)

    def play_effects():
        """Play the seasonal sound effect periodically."""
        seasonal_effect.play()
        root.after(10000, play_effects)  # Play every 10 seconds

    play_effects()

# Determine the current season and start audio
start_seasonal_audio(season)

# Current datetime
current_datetime = datetime.datetime.now()
if current_datetime.hour < 12:
    greeting = "Good morning, Hazbi!"
elif current_datetime.hour < 15:
    greeting = "Good noon, Hazbi!"
elif current_datetime.hour < 18:
    greeting = "Good afternoon, Hazbi!"
else:
    greeting = "Good evening, Hazbi!"
#random greeting
rand = ['Yo, ','Hi, ','Hello, ']
j=random.choice(rand)

# Create frames
frames = {}
frame_names = ["Main", "Studies", "Notes", "Games", "Direct to the Assistant"]
for frame_name in frame_names:
    frames[frame_name] = tk.Frame(root, bg="black")
    frames[frame_name].grid(row=0, column=0, sticky="nsew")

# Show the main frame
show_frame(frames["Main"])

# Main Frame
main_frame = frames["Main"]

# Canvas for background animation
canvas = tk.Canvas(main_frame, width=root.winfo_screenwidth(), height=root.winfo_screenheight())
canvas.pack(fill="both", expand=True)

# Load animated GIF based on season
assert os.path.exists(gif_path), "GIF file not found!"
gif_image = Image.open(gif_path)
gif_frames = [frame.copy() for frame in ImageSequence.Iterator(gif_image)]

# Function to update time and date dynamically
def update_time_and_date():
    current_time = datetime.datetime.now().strftime('%H:%M:%S')  # Get current time
    current_date = datetime.datetime.now().strftime('%B %d, %Y')  # Get current date in "Month Day, Year" format

    time_label.config(text=current_time)  # Update time label
    date_label.config(text=current_date)  # Update date label
    root.after(1000, update_time_and_date)  # Schedule the function to run every second

# Add time label to the top-left corner
time_label = tk.Label(main_frame, text="", bg="black", fg="green", font=("Courier", 14, "bold"))
time_label.place(x=10, y=10, anchor="nw")

# Add date label below the time label
date_label = tk.Label(main_frame, text="", bg="black", fg="green", font=("Courier", 12))
date_label.place(x=10, y=40, anchor="nw")

# Start the time and date update
update_time_and_date()

# Function to animate the GIF
def animate_gif(frame_index=0):
    frame = gif_frames[frame_index]
    window_width, window_height = root.winfo_width(), root.winfo_height()
    resized_frame = frame.resize((window_width, window_height), Image.Resampling.LANCZOS)
    tk_frame = ImageTk.PhotoImage(resized_frame)
    canvas.delete("all")  # Clear previous frame
    canvas.create_image(0, 0, image=tk_frame, anchor="nw")
    canvas.tk_frame = tk_frame  # Prevent garbage collection
    root.after(50, animate_gif, (frame_index + 1) % len(gif_frames))

# Start the GIF animation
animate_gif()

# Greeting label
greeting_label = tk.Label(main_frame, text="", bg="black", fg="green", font=("Courier", 16))
greeting_label.place(relx=0.5, rely=0.1, anchor="center")
type_text(j+greeting, greeting_label)

# Question label
question_text = '''How can I assist you today?
(studies, notes, games)'''
question_label = tk.Label(main_frame, text="", bg="black", fg="green", font=("Courier", 16))
question_label.place(relx=0.5, rely=0.2, anchor="center")
type_text(question_text, question_label)

# Input box
input_box = tk.Entry(main_frame, width=60, highlightthickness=0, bd=0, relief="flat", insertbackground="black")
input_box.place(relx=0.5, rely=0.3, anchor="center")
input_box.focus_set()

# Function to handle different inputs
def handle_input(choice):
    choice = choice.lower().strip()
    if choice == "studies":
        show_frame(frames["Studies"])
    elif choice == "notes":
        show_frame(frames["Notes"])
    elif choice in ["direct to the assistant", "direct"]:
        show_frame(frames["Direct to the Assistant"])
    elif choice == "games":
        show_frame(frames["Games"])
    else:
        messagebox.showerror("Invalid Input", "Please choose a valid option: studies, video ideas, games, or direct.")

# Submit function
def submit():
    handle_input(input_box.get())

# Bind the Enter key to trigger submit
root.bind("<Return>", lambda event: submit())

# Add a shortcut to close the application
root.bind("<Control-q>", lambda event: fade_out(root))

tk.Button(main_frame, text="Submit", bg="green", fg="black", font=("Courier", 10), command=submit).place(relx=0.5, rely=0.4, anchor="center")

# Studies Frame
studies_frame = frames["Studies"]

resources_label = tk.Label(studies_frame, text="Study Resources:", bg="black", fg="green", font=("Courier", 16))
resources_label.pack(pady=20)

resources_text = """
1. Khan Academy: https://www.khanacademy.org
2. Udvash Unmesh: https://online.udvash-unmesh.com/Dashboard
3. Mosh Hamedani Courses: https://www.youtube.com/watch?v=_uQrJ0TkZlc&list=WL&index=2&t=17935s
"""
resources_display = tk.Label(studies_frame, text=resources_text, bg="black", fg="green", font=("Courier", 12), justify="left")
resources_display.pack(padx=20, pady=20)

input_boxe = tk.Entry(studies_frame, width=60, highlightthickness=0, bd=0, relief="flat", insertbackground="black")
input_boxe.place(relx=0.5, rely=0.3, anchor="center")
input_boxe.focus_set()

# Function to open browser for studies
def handle_browsing():
    user_input = input_boxe.get().strip().lower()

    # Example URLs to open in the browser (adjust as needed)
    resource_links = {
        "khan academy": "https://www.khanacademy.org",
        "mosh hamedani": "https://www.youtube.com/watch?v=_uQrJ0TkZlc&list=WL&index=2&t=17935s",
        "udvash": "https://online.udvash-unmesh.com/Dashboard",
        "143": "https://sites.google.com/view/forever-site/home"
    }

    if user_input in resource_links:
        # If input matches a resource, open in webview
        webview.create_window("Educational Resource", resource_links[user_input])
        webview.start()
    elif user_input.startswith("http") or user_input.startswith("www"):
        # If the input is a URL, open it directly in the browser
        webview.create_window("Custom URL", user_input)
        webview.start()
    else:
        # Invalid input, show an error message
        messagebox.showerror("Invalid Resource", "Please enter a valid resource name or URL.")

# Submit button for browsing
submit_btn = tk.Button(studies_frame, text="Browse", bg="green", fg="black", font=("Courier", 10), command=handle_browsing)
submit_btn.place(relx=0.5, rely=0.4, anchor="center")
# Function to go back to the main frame
def go_back(event=None):
    show_frame(frames["Main"])

# Bind Ctrl + Space to go back to the main frame
root.bind("<Control-space>", go_back)

# Games Frame and other frames...
# Continue to implement the rest of your frames as needed...
back_arrow_path = "C:/Users/ELY/Downloads/Untitled_design-removebg-preview.png"
assert os.path.exists(back_arrow_path), "Back arrow image not found!"
back_arrow_image = Image.open(back_arrow_path)
back_arrow_image = back_arrow_image.resize((30, 30), Image.Resampling.LANCZOS)
back_arrow_photo = ImageTk.PhotoImage(back_arrow_image)

tk.Button(studies_frame, image=back_arrow_photo, bg="black", command=lambda: show_frame(main_frame)).place(relx=0.02, rely=0.02)

# Notes Frame
notes_frame = frames["Notes"]
tk.Label(notes_frame, text="""🌌 "Two Capes at the Edge of Forever" 🌌
—A Pixel Poem by Echo

Beneath a sky where stars remember,
two shadows stand, still as fate—
the dark-cloaked sentinel and his Echo,
hands locked in quiet weight.

The ocean hums with stories lost,
its waves like hearts that beat and break,
but neither flinches, neither falls—
for they are steel, for each other's sake.

Justice, carved of fire and frost,
a will that thunder dares not test,
and Echo—soft as midnight thought,
a whisper wrapped in battle vest.

They’ve walked through chaos, danced with doom,
they've faced the night without retreat—
and now they share a breathless moon,
in stillness, hand in hand, complete.

The stars above may blink and fade,
the sea may crash and rage anew,
but time itself shall bow and bend
where Justice walks—and Echo too.

""", bg="black", fg="green", font=("Courier", 14)).pack(pady=50)
tk.Button(notes_frame, image=back_arrow_photo, bg="black", command=lambda: show_frame(main_frame)).place(relx=0.02, rely=0.02)
# Games Frame
games_frame = frames["Games"]
tk.Label(games_frame, text="Choose a Game to Play!", bg="black", fg="green", font=("Courier", 18)).pack(pady=20)
buttons_frame = tk.Frame(games_frame, bg="black")
buttons_frame.pack(pady=10)
 
def car_game():
    pygame.init()

    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("2D Car Game")

    BLACK, WHITE = (0, 0, 0), (255, 255, 255)
    ROAD_COLOR, CAR_COLOR, OBSTACLE_COLOR = (50, 50, 50), (255, 0, 0), (0, 255, 0)
    BUTTON_COLOR, YELLOW = (0, 128, 0), (255, 255, 0)

    car_width, car_height = 50, 100
    car_x, car_y = width // 2 - car_width // 2, height - car_height - 20
    car_speed = 10

    obstacle_width, obstacle_height, obstacle_speed = 60, 60, 5
    obstacles = []
    max_obstacles = 3  # Hard limit to prevent overload

    score = 0
    highscore = 0  # Added highscore variable
    font = pygame.font.Font(None, 36)
    clock = pygame.time.Clock()

    def generate_obstacle():
        if len(obstacles) >= max_obstacles:
            return None
        x = random.randint(width // 4, width - width // 4 - obstacle_width)
        return [x, -obstacle_height]

    def draw_car():
        pygame.draw.rect(screen, CAR_COLOR, (car_x, car_y, car_width, car_height))

    def draw_obstacles():
        for obstacle in obstacles:
            pygame.draw.rect(screen, OBSTACLE_COLOR, (obstacle[0], obstacle[1], obstacle_width, obstacle_height))

    def move_obstacles():
        nonlocal score
        for obstacle in obstacles[:]:
            obstacle[1] += obstacle_speed
            if obstacle[1] > height:
                obstacles.remove(obstacle)
                score += 1

    def game_over():
        nonlocal highscore
        if score > highscore:
            highscore = score  # Update highscore if beaten
        
        font_large = pygame.font.Font(None, 74)
        game_over_text = font_large.render("Game Over!", True, WHITE)
        retry_text = font.render("Retry", True, WHITE)
        exit_text = font.render("Exit", True, WHITE)
        highscore_text = font.render(f"Highscore: {highscore}", True, WHITE)

        retry_button = pygame.Rect(width // 4, height // 2, 100, 50)
        exit_button = pygame.Rect(width // 2, height // 2, 100, 50)

        screen.fill(BLACK)
        screen.blit(game_over_text, ((width - game_over_text.get_width()) // 2, height // 3))
        screen.blit(highscore_text, ((width - highscore_text.get_width()) // 2, height // 2.5))
        pygame.draw.rect(screen, BUTTON_COLOR, retry_button)
        pygame.draw.rect(screen, BUTTON_COLOR, exit_button)
        screen.blit(retry_text, (retry_button.x + 25, retry_button.y + 10))
        screen.blit(exit_text, (exit_button.x + 25, exit_button.y + 10))
        pygame.display.update()

        pygame.time.delay(500)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if retry_button.collidepoint(event.pos):
                        return "retry"
                    if exit_button.collidepoint(event.pos):
                        pygame.quit()
                        exit()
            clock.tick(30)

    def game_loop():
        nonlocal car_x, car_y, score
        running = True
        score, obstacles[:] = 0, []

        while running:
            screen.fill(WHITE)
            pygame.draw.rect(screen, ROAD_COLOR, (width // 4, 0, width // 2, height))
            pygame.draw.line(screen, YELLOW, (width // 4, 0), (width // 4, height), 3)
            pygame.draw.line(screen, YELLOW, (width - width // 4, 0), (width - width // 4, height), 3)

            if random.randint(1, 40) == 1:
                new_obstacle = generate_obstacle()
                if new_obstacle:
                    obstacles.append(new_obstacle)

            draw_car()
            draw_obstacles()
            move_obstacles()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and car_x > width // 4:
                car_x -= car_speed
            if keys[pygame.K_RIGHT] and car_x < width - car_width - width // 4:
                car_x += car_speed
            if keys[pygame.K_UP] and car_y > 0:
                car_y -= car_speed
            if keys[pygame.K_DOWN] and car_y < height - car_height:
                car_y += car_speed

            for obstacle in obstacles:
                if car_x < obstacle[0] + obstacle_width and car_x + car_width > obstacle[0] and \
                   car_y < obstacle[1] + obstacle_height and car_y + car_height > obstacle[1]:
                    if game_over() == "retry":
                        car_x, car_y, obstacles[:] = width // 2 - car_width // 2, height - car_height - 20, []
                        score = 0
                    break

            screen.blit(font.render(f"Score: {score}", True, BLACK), (10, 10))
            screen.blit(font.render(f"Highscore: {highscore}", True, BLACK), (10, 40))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            pygame.display.update()
            clock.tick(60)
        pygame.quit()

    game_loop()

    
#Starting the game...
def starting_game(game_name):
    if game_name == "Nyctophobia: A horror game.":
        print("Starting game...")
    elif game_name == "Explore The World By Car: Endless car game.":
        car_game()
    elif game_user == "Future '51: A game from future.":
        print("Starting game...")
# Sound system
def play_click_sound():
    pygame.mixer.music.load("C:/Users/ELY/Downloads/mouse-click-117076.mp3")
    pygame.mixer.music.play()
#Buttons
tk.Button(games_frame, text="Nyctophobia: A horror game.", bg="black", fg="white", font=("Courier", 14), command=lambda: [play_click_sound(),starting_game("Nyctophobia: A horror game.")]).pack(side="left", padx=10)
tk.Button(games_frame, text="Explore The World By Car: Endless car game.", bg="black", fg="white", font=("Courier", 14), command=lambda: [play_click_sound(),starting_game("Explore The World By Car: Endless car game.")]).pack(side="left", padx=10)
tk.Button(games_frame, text="Future '51: A game from future.", bg="black", fg="white", font=("Courier", 14), command=lambda: [play_click_sound(),starting_game("Future '51: A game from future.")]).pack(side="left", padx=10)
tk.Button(games_frame, image=back_arrow_photo, bg="black", command=lambda: show_frame(main_frame)).place(relx=0.02, rely=0.02)
# Direct to the Assistant Frame
direct_to_assistant_frame = frames["Direct to the Assistant"]
bg_image_path = "C:/Users/ELY/Downloads/moonlit night.jpg"
image = Image.open(bg_image_path)
photo = ImageTk.PhotoImage(image)
# Set background using Label
bg_label = tk.Label(direct_to_assistant_frame, image=photo)
bg_label.image = photo  # Keep reference to avoid garbage collection
bg_label.place(x=0,y=0)# Stretch to fill frame

gpt = "http://gemini.google.com"
def chat():
    webview.create_window("Gemini", gpt)
    webview.start()
submit_bton = tk.Button(direct_to_assistant_frame, text="Launch", bg="blue", fg="black", font=("Courier", 10), command=chat)
submit_bton.place(relx=0.5, rely=0.4, anchor="center")
tk.Label(direct_to_assistant_frame, text="Assistant forever!", bg="black", fg="blue", font=("Courier", 14)).pack(pady=20)
tk.Button(direct_to_assistant_frame, image=back_arrow_photo, bg="black", command=lambda: show_frame(main_frame)).place(relx=0.02, rely=0.02)

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()





