import tkinter as tk
from tkinter import messagebox
import joblib
import os
import sys

# ------------------------------
# Get correct base path
# ------------------------------

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ------------------------------
# Load Models
# ------------------------------

similarity = joblib.load(
    os.path.join(BASE_DIR, "Models", "movie_similarity.pkl")
)

movie_ids = joblib.load(
    os.path.join(BASE_DIR, "Models", "movie_ids.pkl")
)

movies = joblib.load(
    os.path.join(BASE_DIR, "Models", "movies.pkl")
)

# ------------------------------
# Recommend Movies
# ------------------------------

def recommend():

    movie_name = movie_entry.get().strip()

    if movie_name == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a movie name."
        )
        return

    movie = movies[
        movies["title"].str.lower() == movie_name.lower()
    ]

    if movie.empty:
        result_box.delete(1.0, tk.END)
        result_box.insert(
            tk.END,
            "Movie not found."
        )
        return

    movie_id = movie.iloc[0]["movieId"]

    if movie_id not in movie_ids:
        result_box.delete(1.0, tk.END)
        result_box.insert(
            tk.END,
            "Movie ID not found."
        )
        return

    index = movie_ids.index(movie_id)

    distances = similarity[index]

    recommended_movies = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:11]

    result_box.delete(1.0, tk.END)

    result_box.insert(
        tk.END,
        "Top 10 Recommended Movies\n\n"
    )

    for i, movie_data in enumerate(recommended_movies, start=1):

        movie_id = movie_ids[movie_data[0]]

        title = movies[
            movies["movieId"] == movie_id
        ]["title"].values[0]

        result_box.insert(
            tk.END,
            f"{i}. {title}\n"
        )

# ------------------------------
# Clear
# ------------------------------

def clear():

    movie_entry.delete(0, tk.END)

    result_box.delete(1.0, tk.END)
    # ------------------------------
# GUI
# ------------------------------

root = tk.Tk()

root.title("Movie Recommendation System")

root.geometry("800x650")

root.configure(bg="#F5F7FA")

root.resizable(False, False)

# ------------------------------
# Heading
# ------------------------------

title = tk.Label(
    root,
    text="🎬 Movie Recommendation System",
    font=("Arial", 22, "bold"),
    bg="#F5F7FA"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Find 10 similar movies instantly",
    font=("Arial", 12),
    bg="#F5F7FA"
)

subtitle.pack()

# ------------------------------
# Input
# ------------------------------

label = tk.Label(
    root,
    text="Enter Movie Name:",
    font=("Arial", 13),
    bg="#F5F7FA"
)

label.pack(pady=10)

movie_entry = tk.Entry(
    root,
    width=45,
    font=("Arial", 14)
)

movie_entry.pack()

# ------------------------------
# Buttons
# ------------------------------

button_frame = tk.Frame(root, bg="#F5F7FA")

button_frame.pack(pady=15)

recommend_btn = tk.Button(
    button_frame,
    text="Recommend",
    font=("Arial", 12, "bold"),
    width=15,
    command=recommend
)

recommend_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    width=15,
    command=clear
)

clear_btn.grid(row=0, column=1, padx=10)

# ------------------------------
# Result Box
# ------------------------------

result_box = tk.Text(
    root,
    width=70,
    height=18,
    font=("Arial", 11)
)

result_box.pack(pady=15)

# ------------------------------
# Footer
# ------------------------------

footer = tk.Label(
    root,
    text="Developed using Python • Pandas • Scikit-Learn • Tkinter",
    font=("Arial", 10),
    fg="gray",
    bg="#F5F7FA"
)

footer.pack(side="bottom", pady=15)

root.mainloop()