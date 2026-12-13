# Name: Mollee Beck
# Course: CSD-325 Advanced Python
# Assignment: Module 10 - GUI ToDo
# Date: December 13, 2026
# Description: A graphical To-Do List application that allows users
# to add, view, scroll through, and delete tasks.

# Import tkinter to create the graphical user interface.
import tkinter as tk

# Import messagebox to display confirmation messages.
import tkinter.messagebox as msg


# Create the Todo class using Tkinter's main window.
class Todo(tk.Tk):

    # Initialize the application and set up the window.
    def __init__(self, tasks=None):
        super().__init__()

        # Create an empty task list if no tasks are provided.
        if not tasks:
            self.tasks = []
        else:
            self.tasks = tasks

        # Create the canvas and frames used to organize the task list.
        self.tasks_canvas = tk.Canvas(self)
        self.tasks_frame = tk.Frame(self.tasks_canvas)
        self.text_frame = tk.Frame(self)

        # Create a vertical scrollbar for the task list.
        self.scrollbar = tk.Scrollbar(
            self.tasks_canvas,
            orient="vertical",
            command=self.tasks_canvas.yview
        )

        # Connect the scrollbar to the canvas.
        self.tasks_canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # Set the window title and size.
        self.title("Beck-ToDo")
        self.geometry("300x400")

        # Create the menu bar.
        self.menu_bar = tk.Menu(self)
        self.config(menu=self.menu_bar)

        # Create the File menu.
        self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="File", menu=self.file_menu)

        # Add an Exit option to close the application.
        self.file_menu.add_command(label="Exit", command=self.destroy)

        # Create the text box where users enter new tasks.
        self.task_create = tk.Text(
            self.text_frame,
            height=3,
            bg="white",
            fg="black"
        )

        # Display the canvas and scrollbar.
        self.tasks_canvas.pack(
            side=tk.TOP, fill=tk.BOTH, expand=1
        )
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Place the task frame inside the canvas.
        self.canvas_frame = self.tasks_canvas.create_window(
            (0, 0), window=self.tasks_frame, anchor="n"
        )

        # Place the task entry box at the bottom of the window.
        self.task_create.pack(side=tk.BOTTOM, fill=tk.X)
        self.text_frame.pack(side=tk.BOTTOM, fill=tk.X)

        # Automatically place the cursor in the task entry box.
        self.task_create.focus_set()

        # Create a label with instructions for adding and deleting tasks.
        todo1 = tk.Label(
            self.tasks_frame,
            text="Add Items Here - Right Click to Delete",
            bg="#9932CC",
            fg="white",
            pady=10
        )

        # Bind a right mouse click to the task deletion method.
        todo1.bind("<Button-3>", self.remove_task)

        # Add the instruction label to the task list.
        self.tasks.append(todo1)

        # Display all tasks in the task list.
        for task in self.tasks:
            task.pack(side=tk.TOP, fill=tk.X)

        # Bind the Enter key to the method that adds a task.
        self.bind("<Return>", self.add_task)

        # Update the scrollable area when the window changes size.
        self.bind("<Configure>", self.on_frame_configure)

        # Bind mouse wheel actions to the scrolling method.
        self.bind_all("<MouseWheel>", self.mouse_scroll)
        self.bind_all("<Button-4>", self.mouse_scroll)
        self.bind_all("<Button-5>", self.mouse_scroll)

        # Adjust task width when the canvas changes size.
        self.tasks_canvas.bind("<Configure>", self.task_width)

        # Set two alternating color schemes for the tasks.
        self.colour_schemes = [
            {"bg": "#9932CC", "fg": "white"},
            {"bg": "#FFD700", "fg": "black"}
        ]

    # Add a new task when the user presses Enter.
    def add_task(self, event=None):

        # Get the text entered by the user.
        task_text = self.task_create.get(1.0, tk.END).strip()

        # Only add a task if the entry is not empty.
        if len(task_text) > 0:

            # Create a label containing the new task.
            new_task = tk.Label(
                self.tasks_frame,
                text=task_text,
                pady=10
            )

            # Apply the appropriate alternating color.
            self.set_task_colour(len(self.tasks), new_task)

            # Bind a right mouse click to delete the task.
            new_task.bind("<Button-3>", self.remove_task)

            # Display the new task.
            new_task.pack(side=tk.TOP, fill=tk.X)

            # Add the new task to the task list.
            self.tasks.append(new_task)

        # Clear the entry box after adding a task.
        self.task_create.delete(1.0, tk.END)

    # Remove a task after the user confirms deletion.
    def remove_task(self, event):

        # Identify which task was clicked.
        task = event.widget

        # Ask the user to confirm before deleting the task.
        if msg.askyesno(
            "Really Delete?",
            "Delete " + task.cget("text") + "?"
        ):

            # Remove the task from the list and the window.
            self.tasks.remove(task)
            task.destroy()

            # Update the colors of the remaining tasks.
            self.recolour_tasks()

    # Reapply alternating colors after a task is deleted.
    def recolour_tasks(self):
        for index, task in enumerate(self.tasks):
            self.set_task_colour(index, task)

    # Set the background and text colors for a task.
    def set_task_colour(self, position, task):

        # Determine whether the task should use the first or second color.
        _, task_style_choice = divmod(position, 2)

        # Select the correct color scheme.
        my_scheme_choice = self.colour_schemes[task_style_choice]

        # Apply the selected background and text colors.
        task.configure(bg=my_scheme_choice["bg"])
        task.configure(fg=my_scheme_choice["fg"])

    # Update the scrollable area when the window changes size.
    def on_frame_configure(self, event=None):
        self.tasks_canvas.configure(
            scrollregion=self.tasks_canvas.bbox("all")
        )

    # Make each task fill the available canvas width.
    def task_width(self, event):
        canvas_width = event.width
        self.tasks_canvas.itemconfig(
            self.canvas_frame, width=canvas_width
        )

    # Allow users to scroll through tasks with the mouse wheel.
    def mouse_scroll(self, event):

        # Handle scrolling on Windows and macOS.
        if event.delta:
            self.tasks_canvas.yview_scroll(
                int(-1 * (event.delta / 120)), "units"
            )

        # Handle scrolling on Linux.
        else:
            if event.num == 5:
                move = 1
            else:
                move = -1

            self.tasks_canvas.yview_scroll(move, "units")


# Run the application when this file is opened directly.
if __name__ == "__main__":
    todo = Todo()
    todo.mainloop()