import random
import news_data
import tkinter as tk

# Function to generate headline
def generate_headline():
    headline = f"{random.choice(news_data.subjects)} {random.choice(news_data.actions)} {random.choice(news_data.objects)} {random.choice(news_data.places)}"
    output_label.config(text=headline)

# Create window
root = tk.Tk()
root.title("Fake News Generator")
root.geometry("400x300")

# Title
title_label = tk.Label(root, text="Fake News Generator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Button
generate_button = tk.Button(root, text="Generate Headline", command=generate_headline)
generate_button.pack(pady=20)

# Output
output_label = tk.Label(root, text="", wraplength=350, font=("Arial", 12))
output_label.pack(pady=20)

# Run app
root.mainloop()