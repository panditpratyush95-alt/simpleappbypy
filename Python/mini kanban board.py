import tkinter as tk
from tkinter import messagebox

class KanbanBoard:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Kanban Board 🗂️")
        self.root.geometry("900x600")

        # Data structure: each column stores a list of card text strings
        self.columns = {
            "To Do": [],
            "In Progress": [],
            "Done": []
        }

        # UI setup
        self.create_widgets()

    def create_widgets(self):
        # Top frame for adding new cards
        top_frame = tk.Frame(self.root, bg="#f0f0f0", pady=10)
        top_frame.pack(fill=tk.X)

        tk.Label(top_frame, text="New Task:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT, padx=5)
        self.task_entry = tk.Entry(top_frame, width=40, font=("Arial", 12))
        self.task_entry.pack(side=tk.LEFT, padx=5)
        self.task_entry.bind("<Return>", lambda e: self.add_card())  # Enter key to add
        tk.Button(top_frame, text="Add Card ➕", command=self.add_card, font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

        # Main frame for columns
        main_frame = tk.Frame(self.root, bg="#e0e0e0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create three column frames
        col_names = ["To Do", "In Progress", "Done"]
        self.col_frames = {}
        self.col_listboxes = {}

        for i, col_name in enumerate(col_names):
            # Column container
            col_frame = tk.Frame(main_frame, bg="#ffffff", relief=tk.RAISED, bd=2)
            col_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)

            # Column header
            header = tk.Label(col_frame, text=f"{col_name} 📋", font=("Arial", 14, "bold"), bg="#4a90d9", fg="white", pady=5)
            header.pack(fill=tk.X)

            # Listbox to display cards (with drag-and-drop support)
            listbox = tk.Listbox(col_frame, font=("Arial", 11), bg="#fafafa", selectmode=tk.SINGLE,
                                 activestyle='none', bd=0, highlightthickness=0)
            listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

            # Bind events for drag-and-drop
            listbox.bind("<Button-1>", self.on_click)
            listbox.bind("<B1-Motion>", self.on_drag)
            listbox.bind("<ButtonRelease-1>", self.on_drop)
            listbox.bind("<Double-Button-1>", self.delete_card)  # double-click to delete

            self.col_frames[col_name] = col_frame
            self.col_listboxes[col_name] = listbox

        # Initialize with some sample cards
        self.add_sample_cards()

    def add_sample_cards(self):
        samples = {
            "To Do": ["Write documentation 📝", "Fix login bug 🐛"],
            "In Progress": ["Design new UI 🎨"],
            "Done": ["Setup CI/CD ✅", "Code review 🔍"]
        }
        for col, cards in samples.items():
            for card in cards:
                self.columns[col].append(card)
                self.col_listboxes[col].insert(tk.END, card)

    def add_card(self):
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("Empty Task", "Please enter a task name.")
            return
        # Add to "To Do" column by default
        self.columns["To Do"].append(task)
        self.col_listboxes["To Do"].insert(tk.END, task)
        self.task_entry.delete(0, tk.END)

    def delete_card(self, event):
        # Find which listbox was double-clicked
        widget = event.widget
        col_name = self.get_column_name(widget)
        if col_name is None:
            return
        selection = widget.curselection()
        if not selection:
            return
        index = selection[0]
        card_text = widget.get(index)
        # Confirm deletion
        if messagebox.askyesno("Delete Card", f"Delete '{card_text}'?"):
            del self.columns[col_name][index]
            widget.delete(index)

    # --- Drag-and-Drop Logic ---
    def get_column_name(self, listbox):
        """Return the column name that contains this listbox."""
        for col, lb in self.col_listboxes.items():
            if lb == listbox:
                return col
        return None

    def on_click(self, event):
        widget = event.widget
        # Record the item being dragged
        selection = widget.curselection()
        if selection:
            self.drag_data = {
                "widget": widget,
                "col": self.get_column_name(widget),
                "index": selection[0],
                "text": widget.get(selection[0])
            }
        else:
            self.drag_data = None

    def on_drag(self, event):
        # Visual feedback: change cursor or highlight (optional)
        if self.drag_data:
            self.root.config(cursor="hand2")

    def on_drop(self, event):
        if not self.drag_data:
            return
        # Reset cursor
        self.root.config(cursor="")

        # Determine which listbox we dropped onto
        widget = event.widget
        target_col = self.get_column_name(widget)
        if target_col is None:
            return  # dropped outside any listbox

        # Get the source info
        source_widget = self.drag_data["widget"]
        source_col = self.drag_data["col"]
        source_index = self.drag_data["index"]
        card_text = self.drag_data["text"]

        # If dropping on the same column, reorder (optional: insert at drop position)
        if source_col == target_col:
            # For simplicity, we just leave it in place (no reorder within column)
            return

        # Remove from source column
        del self.columns[source_col][source_index]
        source_widget.delete(source_index)

        # Add to target column (at the end)
        self.columns[target_col].append(card_text)
        widget.insert(tk.END, card_text)

        # Clear drag data
        self.drag_data = None

if __name__ == "__main__":
    root = tk.Tk()
    app = KanbanBoard(root)
    root.mainloop()