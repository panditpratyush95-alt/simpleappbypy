
import tkinter as tk
from tkinter import scrolledtext

def update_counts(event=None):
    """Called on every key release to refresh statistics."""
    text = text_area.get("1.0", "end-1c")  # get all text, excluding trailing newline

    total_chars = len(text)
    chars_no_spaces = len(text.replace(" ", "").replace("\n", ""))

    # Words: split on whitespace, ignore empty strings
    words = text.split()
    word_count = len(words)

    # Lines: count newlines + 1 if last line is not empty
    lines = text.count("\n") + (1 if text else 0)

    # Paragraphs: separated by two or more newlines
    paragraphs = 0
    if text.strip():
        # Split on two+ newlines, count non-empty blocks
        blocks = [b for b in text.split("\n\n") if b.strip()]
        paragraphs = len(blocks)

    # Reading time: 200 words per minute average
    if word_count == 0:
        reading_time = "0 sec"
    else:
        mins = word_count / 200
        if mins < 1:
            secs = int(mins * 60)
            reading_time = f"{secs} sec"
        else:
            full_mins = int(mins)
            secs = int((mins - full_mins) * 60)
            reading_time = f"{full_mins} min {secs} sec"

    # Update labels
    char_total_label.config(text=f"Characters (total): {total_chars}")
    char_no_space_label.config(text=f"Characters (no spaces): {chars_no_spaces}")
    word_label.config(text=f"Words: {word_count}")
    line_label.config(text=f"Lines: {lines}")
    para_label.config(text=f"Paragraphs: {paragraphs}")
    reading_label.config(text=f"Reading time: {reading_time}")

# --- GUI Setup ---
root = tk.Tk()
root.title("📊 Word & Character Counter")
root.geometry("600x500")
root.resizable(True, True)

# Input area
text_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 12),
    padx=10,
    pady=10,
    height=15
)
text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))

# Bind to key release for live updates
text_area.bind("<KeyRelease>", update_counts)

# Stats frame
stats_frame = tk.Frame(root, bg="#f0f0f0")
stats_frame.pack(fill=tk.X, padx=10, pady=(5, 10))

# Create labels in a grid for neat alignment
labels_info = [
    ("char_total", "Characters (total): 0"),
    ("char_no_space", "Characters (no spaces): 0"),
    ("word", "Words: 0"),
    ("line", "Lines: 0"),
    ("para", "Paragraphs: 0"),
    ("reading", "Reading time: 0 sec")
]

for i, (key, text) in enumerate(labels_info):
    lbl = tk.Label(
        stats_frame,
        text=text,
        font=("Segoe UI", 11),
        bg="#f0f0f0",
        anchor="w",
        padx=5
    )
    lbl.grid(row=i//2, column=i%2, sticky="w", pady=2)
    # Store reference for later update
    if key == "char_total":
        char_total_label = lbl
    elif key == "char_no_space":
        char_no_space_label = lbl
    elif key == "word":
        word_label = lbl
    elif key == "line":
        line_label = lbl
    elif key == "para":
        para_label = lbl
    elif key == "reading":
        reading_label = lbl

# Run initial update (empty text)
update_counts()

# Start the GUI loop
root.mainloop()