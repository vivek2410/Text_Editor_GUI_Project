import tkinter as tk
from tkinter import filedialog, colorchooser, font
 
# Define custom font list
FONT_FAMILIES = [
    'Arial', 'Georgia', 'Times New Roman', 'Courier New',
    'Verdana', 'Helvetica', 'Palatino', 'Garamond'
]
 
def read():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        with open(file_path, "r") as file:
            content = file.read()
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, content)
 
def save_file():
    file = filedialog.asksaveasfile(mode='w', defaultextension=".txt",
                                     filetypes=[("Text files", "*.txt"), ("HTML files", "*.html"), ("All files", "*.*")])
    if file:
        file.write(text_box.get("1.0", tk.END))
        file.close()
 
def choose_color():
    color = colorchooser.askcolor()[1]
    if color:
        current_tags["color"] = color
        apply_tags()
 
def change_font_size(*args):
    current_tags["size"] = int(font_size.get())
    apply_tags()
 
def change_font_family(*args):
    current_tags["family"] = font_family.get()
    apply_tags()
 
def toggle_underline():
    current_tags["underline"] = not current_tags.get("underline", False)
    apply_tags()
 
def apply_tags():
    f = font.Font(family=current_tags["family"],
                  size=current_tags["size"],
                  underline=1 if current_tags.get("underline") else 0)
    text_box.configure(font=f, fg=current_tags.get("color", "black"))
 
def undo_action():
    try:
        text_box.edit_undo()
    except:
        pass
 
# Window setup
w = tk.Tk()
w.title("Styled Text Editor (Live Styling)")
w.geometry("700x600")
 
# Store current styling settings
current_tags = {
    "family": "Arial",
    "size": 12,
    "color": "black",
    "underline": False
}
 
# === Top toolbar ===
toolbar = tk.Frame(w)
toolbar.pack(side=tk.TOP, fill=tk.X)
 
# Font dropdowns
font_family = tk.StringVar(value=current_tags["family"])
font_size = tk.StringVar(value=str(current_tags["size"]))
 
tk.Label(toolbar, text="Font:").pack(side=tk.LEFT)
tk.OptionMenu(toolbar, font_family, *FONT_FAMILIES, command=change_font_family).pack(side=tk.LEFT)
 
tk.Label(toolbar, text="Size:").pack(side=tk.LEFT)
tk.OptionMenu(toolbar, font_size, *[str(i) for i in range(8, 33, 2)], command=change_font_size).pack(side=tk.LEFT)
 
# Action buttons
tk.Button(toolbar, text="Text Color", command=choose_color).pack(side=tk.LEFT, padx=5)
tk.Button(toolbar, text="Underline", command=toggle_underline).pack(side=tk.LEFT, padx=5)
tk.Button(toolbar, text="Undo", command=undo_action).pack(side=tk.LEFT, padx=5)
tk.Button(toolbar, text="Open File", command=read).pack(side=tk.LEFT, padx=5)
tk.Button(toolbar, text="Save File", command=save_file).pack(side=tk.LEFT, padx=5)
 
# Text box
text_box = tk.Text(w, wrap='word', undo=True)
text_box.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
 
# Apply default styling
apply_tags()
 
w.mainloop()