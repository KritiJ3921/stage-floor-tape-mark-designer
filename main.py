
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os


class StageFloorTapeDesigner:
    def __init__(self, root):
        self.root = root
        self.root.title("Stage Floor Tape Mark Designer")
        self.root.geometry("1250x800")
        self.root.minsize(1050, 700)
        self.root.configure(bg="#101a35")

        self.marks = []
        self.selected_id = None
        self.next_number = 1
        self.columns = 12
        self.rows = 8
        self.cell_width = 65
        self.cell_height = 55
        self.margin = 45

        self.bg = "#101a35"
        self.panel = "#153b70"
        self.blue = "#1454a5"
        self.cyan = "#20c5dd"
        self.white = "#ffffff"
        self.red = "#e65b68"

        self.create_interface()
        self.draw_stage()
        self.update_dashboard()

    def create_interface(self):
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=20, pady=12)

        tk.Label(
            header,
            text="STAGE FLOOR TAPE MARK DESIGNER",
            font=("Arial", 22, "bold"),
            fg=self.cyan,
            bg=self.bg
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Place numbered floor marks on a measured theatre stage grid",
            font=("Arial", 10),
            fg="#a8c9e8",
            bg=self.bg
        ).pack(anchor="w", pady=5)

        # Dashboard
        dashboard = tk.Frame(self.root, bg=self.bg)
        dashboard.pack(fill="x", padx=20, pady=5)

        self.total_label = self.create_stat(
            dashboard, "TOTAL MARKS", "0"
        )
        self.x_label = self.create_stat(
            dashboard, "X POSITION", "-"
        )
        self.y_label = self.create_stat(
            dashboard, "Y POSITION", "-"
        )
        self.status_label = self.create_stat(
            dashboard, "STATUS", "READY"
        )

        # Main content
        content = tk.Frame(self.root, bg=self.bg)
        content.pack(fill="both", expand=True, padx=20, pady=10)

        # Left controls
        controls = tk.Frame(
            content, bg=self.panel, width=280
        )
        controls.pack(side="left", fill="y", padx=(0, 12))
        controls.pack_propagate(False)

        tk.Label(
            controls,
            text="FLOOR MARK CONTROLS",
            font=("Arial", 14, "bold"),
            fg=self.white,
            bg=self.panel
        ).pack(anchor="w", padx=12, pady=15)

        self.number_var = tk.StringVar()
        self.x_var = tk.StringVar(value="0")
        self.y_var = tk.StringVar(value="0")
        self.label_var = tk.StringVar()

        self.add_field(controls, "Mark Number", self.number_var)
        self.add_field(controls, "Mark Label", self.label_var)
        self.add_field(controls, "X Position (0-11)", self.x_var)
        self.add_field(controls, "Y Position (0-7)", self.y_var)

        self.make_button(
            controls, "ADD FLOOR MARK",
            self.add_mark, self.cyan
        )
        self.make_button(
            controls, "UPDATE SELECTED",
            self.update_mark, "#3699db"
        )
        self.make_button(
            controls, "REMOVE SELECTED",
            self.remove_mark, self.red
        )
        self.make_button(
            controls, "CLEAR ALL MARKS",
            self.clear_marks, "#7776bd"
        )
        self.make_button(
            controls, "RESET FIELDS",
            self.reset_fields, "#718ba8"
        )

        tk.Label(
            controls,
            text="MARK INFORMATION",
            font=("Arial", 11, "bold"),
            fg=self.cyan,
            bg=self.panel
        ).pack(anchor="w", padx=12, pady=(20, 8))

        self.info_label = tk.Label(
            controls,
            text="Select a mark to view its details.",
            font=("Arial", 9),
            fg=self.white,
            bg=self.panel,
            justify="left",
            wraplength=240
        )
        self.info_label.pack(anchor="w", padx=12)

        # Right side stage
        stage_area = tk.Frame(content, bg=self.bg)
        stage_area.pack(side="left", fill="both", expand=True)

        tk.Label(
            stage_area,
            text="STAGE GRID CANVAS",
            font=("Arial", 15, "bold"),
            fg=self.white,
            bg=self.bg
        ).pack(anchor="w", pady=(0, 8))

        self.canvas = tk.Canvas(
            stage_area,
            bg="#082957",
            highlightthickness=2,
            highlightbackground=self.cyan
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<Button-1>", self.canvas_click)

        tk.Label(
            stage_area,
            text="BACK OF STAGE",
            font=("Arial", 10, "bold"),
            fg=self.white,
            bg=self.bg
        ).pack(pady=5)

        tk.Label(
            stage_area,
            text="AUDIENCE / FRONT OF STAGE",
            font=("Arial", 10, "bold"),
            fg=self.cyan,
            bg=self.bg
        ).pack(pady=5)

        # Bottom inventory
        inventory_frame = tk.Frame(self.root, bg=self.bg)
        inventory_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            inventory_frame,
            text="FLOOR MARK COORDINATE LIST",
            font=("Arial", 13, "bold"),
            fg=self.cyan,
            bg=self.bg
        ).pack(anchor="w", pady=5)

        columns = ("number", "label", "x", "y")

        self.tree = ttk.Treeview(
            inventory_frame,
            columns=columns,
            show="headings",
            height=5,
            selectmode="browse"
        )

        headings = {
            "number": "MARK NUMBER",
            "label": "MARK LABEL",
            "x": "X POSITION",
            "y": "Y POSITION"
        }

        for col, heading in headings.items():
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=150, anchor="center")

        self.tree.pack(fill="x")
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_from_list
        )

        # Footer buttons
        footer = tk.Frame(self.root, bg=self.bg)
        footer.pack(fill="x", padx=20, pady=10)

        self.make_footer_button(
            footer, "SAVE LAYOUT", self.save_layout
        )
        self.make_footer_button(
            footer, "LOAD LAYOUT", self.load_layout
        )
        self.make_footer_button(
            footer, "EXIT", self.root.destroy
        )

    def create_stat(self, parent, title, value):
        card = tk.Frame(
            parent, bg="#164b9c",
            highlightbackground="#2766b5",
            highlightthickness=1
        )
        card.pack(side="left", fill="x", expand=True, padx=4)

        tk.Label(
            card, text=title,
            font=("Arial", 9, "bold"),
            fg="#d5e9ff", bg="#164b9c"
        ).pack(pady=(8, 3))

        label = tk.Label(
            card, text=value,
            font=("Arial", 19, "bold"),
            fg=self.white, bg="#164b9c"
        )
        label.pack(pady=(0, 8))

        return label

    def add_field(self, parent, label, variable):
        tk.Label(
            parent, text=label,
            font=("Arial", 10, "bold"),
            fg=self.white, bg=self.panel
        ).pack(anchor="w", padx=12, pady=(7, 3))

        entry = tk.Entry(
            parent,
            textvariable=variable,
            font=("Arial", 11),
            bg="#ffffff",
            fg="#15243b",
            relief="flat"
        )
        entry.pack(fill="x", padx=12, ipady=7)

    def make_button(self, parent, text, command, color):
        tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 9, "bold"),
            bg=color,
            fg="white",
            activebackground="#168ab5",
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        ).pack(fill="x", padx=12, pady=5, ipady=7)

    def make_footer_button(self, parent, text, command):
        tk.Button(
            parent,
            text=text,
            command=command,
            bg="#1764b4",
            fg="white",
            font=("Arial", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=8
        ).pack(side="left", padx=5)

    def draw_stage(self):
        self.canvas.delete("all")

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        if width < 100 or height < 100:
            return

        margin = 45
        cell_w = (width - 2 * margin) / self.columns
        cell_h = (height - 2 * margin) / self.rows

        self.margin = margin
        self.cell_width = cell_w
        self.cell_height = cell_h

        # Draw coordinate grid
        for x in range(self.columns):
            px = margin + x * cell_w

            self.canvas.create_text(
                px + cell_w / 2, 20,
                text=str(x),
                fill=self.white,
                font=("Arial", 9, "bold")
            )

            for y in range(self.rows):
                py = margin + y * cell_h

                if x == 0:
                    self.canvas.create_text(
                        20, py + cell_h / 2,
                        text=chr(65 + y),
                        fill=self.white,
                        font=("Arial", 9, "bold")
                    )

                self.canvas.create_rectangle(
                    px, py,
                    px + cell_w, py + cell_h,
                    outline="#3c83c7",
                    width=1,
                    fill="#103b70"
                )

        # Draw floor marks
        for mark in self.marks:
            x = margin + (mark["x"] + 0.5) * cell_w
            y = margin + (mark["y"] + 0.5) * cell_h

            selected = mark["id"] == self.selected_id
            color = "#ffcf45" if selected else self.cyan

            radius = min(cell_w, cell_h) * 0.27

            self.canvas.create_oval(
                x - radius, y - radius,
                x + radius, y + radius,
                fill=color,
                outline="white",
                width=2
            )

            self.canvas.create_text(
                x, y,
                text=str(mark["number"]),
                fill="#10213d",
                font=("Arial", 10, "bold")
            )

            self.canvas.create_text(
                x, y + radius + 12,
                text=mark["label"][:12],
                fill="white",
                font=("Arial", 8)
            )

    def canvas_click(self, event):
        x = int((event.x - self.margin) / self.cell_width)
        y = int((event.y - self.margin) / self.cell_height)

        if 0 <= x < self.columns and 0 <= y < self.rows:
            self.x_var.set(str(x))
            self.y_var.set(str(y))

            # Select existing mark at clicked position
            for mark in self.marks:
                if mark["x"] == x and mark["y"] == y:
                    self.selected_id = mark["id"]
                    self.number_var.set(str(mark["number"]))
                    self.label_var.set(mark["label"])
                    self.update_inventory()
                    self.update_dashboard()
                    self.update_info(mark)
                    self.draw_stage()
                    return

            self.selected_id = None
            self.update_dashboard()
            self.draw_stage()

    def validate_fields(self):
        try:
            x = int(self.x_var.get())
            y = int(self.y_var.get())
            number = int(self.number_var.get())
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter valid integer values for mark number and coordinates."
            )
            return None

        if number <= 0:
            messagebox.showerror(
                "Invalid Number",
                "Mark number must be greater than zero."
            )
            return None

        if not (0 <= x < self.columns):
            messagebox.showerror(
                "Invalid X Position",
                "X must be between 0 and 11."
            )
            return None

        if not (0 <= y < self.rows):
            messagebox.showerror(
                "Invalid Y Position",
                "Y must be between 0 and 7."
            )
            return None

        label = self.label_var.get().strip()

        if not label:
            messagebox.showerror(
                "Missing Label",
                "Enter a mark label."
            )
            return None

        return number, label, x, y

    def add_mark(self):
        values = self.validate_fields()

        if not values:
            return

        number, label, x, y = values

        if any(m["number"] == number for m in self.marks):
            messagebox.showerror(
                "Duplicate Number",
                "This mark number already exists."
            )
            return

        if any(m["x"] == x and m["y"] == y for m in self.marks):
            messagebox.showerror(
                "Position Occupied",
                "Another floor mark already occupies this position."
            )
            return

        mark = {
            "id": self.next_number,
            "number": number,
            "label": label,
            "x": x,
            "y": y
        }

        self.next_number += 1
        self.marks.append(mark)
        self.selected_id = mark["id"]

        self.refresh_all()
        self.update_info(mark)
        self.reset_fields(keep_selection=True)

        self.status_label.config(text="MARK ADDED")

    def update_mark(self):
        if self.selected_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Select a mark before updating."
            )
            return

        values = self.validate_fields()

        if not values:
            return

        number, label, x, y = values

        for mark in self.marks:
            if mark["id"] != self.selected_id:
                if mark["number"] == number:
                    messagebox.showerror(
                        "Duplicate Number",
                        "This mark number already exists."
                    )
                    return

                if mark["x"] == x and mark["y"] == y:
                    messagebox.showerror(
                        "Position Occupied",
                        "Another mark occupies this position."
                    )
                    return

        for mark in self.marks:
            if mark["id"] == self.selected_id:
                mark.update({
                    "number": number,
                    "label": label,
                    "x": x,
                    "y": y
                })
                self.update_info(mark)
                break

        self.refresh_all()
        self.status_label.config(text="MARK UPDATED")

    def remove_mark(self):
        if self.selected_id is None:
            messagebox.showwarning(
                "Selection Required",
                "Select a mark to remove."
            )
            return

        self.marks = [
            m for m in self.marks
            if m["id"] != self.selected_id
        ]

        self.selected_id = None
        self.refresh_all()
        self.reset_fields()
        self.status_label.config(text="MARK REMOVED")

    def clear_marks(self):
        if not self.marks:
            return

        confirm = messagebox.askyesno(
            "Clear All",
            "Remove all floor marks?"
        )

        if confirm:
            self.marks.clear()
            self.selected_id = None
            self.refresh_all()
            self.reset_fields()
            self.status_label.config(text="ALL MARKS CLEARED")

    def reset_fields(self, keep_selection=False):
        if not keep_selection:
            self.selected_id = None
            self.number_var.set("")
            self.label_var.set("")

        self.x_var.set("0")
        self.y_var.set("0")
        self.update_dashboard()
        self.draw_stage()

    def select_from_list(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        mark_id = int(selected[0])

        for mark in self.marks:
            if mark["id"] == mark_id:
                self.selected_id = mark_id
                self.number_var.set(str(mark["number"]))
                self.label_var.set(mark["label"])
                self.x_var.set(str(mark["x"]))
                self.y_var.set(str(mark["y"]))

                self.update_info(mark)
                self.draw_stage()
                self.update_dashboard()
                break

    def update_info(self, mark):
        self.info_label.config(
            text=(
                f"Mark: {mark['number']}\n"
                f"Label: {mark['label']}\n"
                f"X Position: {mark['x']}\n"
                f"Y Position: {mark['y']}\n"
                f"Grid: {chr(65 + mark['y'])}{mark['x']}"
            )
        )

    def update_inventory(self):
        self.tree.selection_set(str(self.selected_id))

    def update_dashboard(self):
        self.total_label.config(text=str(len(self.marks)))

        selected = next(
            (m for m in self.marks
             if m["id"] == self.selected_id),
            None
        )

        if selected:
            self.x_label.config(text=str(selected["x"]))
            self.y_label.config(text=str(selected["y"]))
        else:
            self.x_label.config(text="-")
            self.y_label.config(text="-")

    def refresh_all(self):
        self.update_inventory_list()
        self.update_dashboard()
        self.draw_stage()

    def update_inventory_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for mark in self.marks:
            self.tree.insert(
                "",
                "end",
                iid=str(mark["id"]),
                values=(
                    mark["number"],
                    mark["label"],
                    mark["x"],
                    mark["y"]
                )
            )

        if self.selected_id is not None:
            if self.tree.exists(str(self.selected_id)):
                self.tree.selection_set(str(self.selected_id))

    def save_layout(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON Files", "*.json")],
            initialfile="stage_marks.json"
        )

        if not filename:
            return

        data = {
            "project": "Stage Floor Tape Mark Designer",
            "columns": self.columns,
            "rows": self.rows,
            "marks": self.marks,
            "next_number": self.next_number
        }

        try:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            messagebox.showinfo(
                "Saved",
                "Stage layout saved successfully."
            )
            self.status_label.config(text="SAVED")

        except (OSError, TypeError) as error:
            messagebox.showerror(
                "Save Error",
                str(error)
            )

    def load_layout(self):
        filename = filedialog.askopenfilename(
            filetypes=[("JSON Files", "*.json")]
        )

        if not filename:
            return

        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            marks = data.get("marks", [])

            if not isinstance(marks, list):
                raise ValueError("Invalid mark list.")

            validated = []
            numbers = set()
            positions = set()
            ids = set()

            for mark in marks:
                number = int(mark["number"])
                x = int(mark["x"])
                y = int(mark["y"])
                label = str(mark["label"]).strip()
                mark_id = int(mark["id"])

                if number <= 0 or mark_id <= 0 or not label:
                    raise ValueError("Invalid mark information.")

                if not (0 <= x < self.columns and
                        0 <= y < self.rows):
                    raise ValueError("Mark coordinates are out of range.")

                if number in numbers or (x, y) in positions or mark_id in ids:
                    raise ValueError("Duplicate mark information.")

                numbers.add(number)
                positions.add((x, y))
                ids.add(mark_id)

                validated.append({
                    "id": mark_id,
                    "number": number,
                    "label": label,
                    "x": x,
                    "y": y
                })

            self.marks = validated
            self.next_number = max(
                int(data.get("next_number", 1)),
                max(ids, default=0) + 1
            )
            self.selected_id = None

            self.refresh_all()
            self.reset_fields()

            self.status_label.config(text="LOADED")

            messagebox.showinfo(
                "Loaded",
                "Stage layout loaded successfully."
            )

        except (OSError, ValueError, KeyError, TypeError,
                json.JSONDecodeError) as error:
            messagebox.showerror(
                "Load Error",
                f"Could not load layout:\n{error}"
            )


def main():
    root = tk.Tk()
    app = StageFloorTapeDesigner(root)

    root.bind(
        "<Configure>",
        lambda event: app.draw_stage()
        if event.widget == root else None
    )

    root.mainloop()


if __name__ == "__main__":
    main()
