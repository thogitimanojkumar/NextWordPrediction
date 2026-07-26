import tkinter as tk
from tkinter import StringVar, ttk, messagebox
from markov_model import MarkovModel
from spell_utils import check_spelling


class MarkovTextPredictorApp:
    def __init__(self, root, model):
        self.root = root
        self.model = model
        self.input_var = StringVar()
        self.suggestion_var = StringVar()
        self.error_var = StringVar()

        self._configure_style()
        self._create_widgets()
        self._start_blinking()

    def _configure_style(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', font=('Poppins', 12), padding=8)
        style.map('TButton', background=[('active', '#4ade80')], foreground=[('active', 'black')])

    def _create_widgets(self):
        frame = tk.Frame(self.root, bg='#ffffff', bd=8, relief=tk.RIDGE)
        frame.pack(pady=30, padx=30, fill=tk.BOTH, expand=True)

        title_label = tk.Label(
            frame,
            text='Markov Text Predictor',
            font=('Poppins', 20, 'bold'),
            bg='#ffffff',
            fg='#6366f1'
        )
        title_label.pack(pady=10)

        self.input_entry = tk.Entry(
            frame,
            textvariable=self.input_var,
            font=('Poppins', 16),
            width=45,
            bd=5,
            relief=tk.GROOVE
        )
        self.input_entry.pack(pady=10)
        self.input_entry.bind('<KeyRelease>', self.on_type)

        self.error_label = tk.Label(
            frame,
            textvariable=self.error_var,
            font=('Poppins', 12),
            fg='#ef4444',
            bg='#ffffff'
        )
        self.error_label.pack(pady=5)

        self.suggestion_label = tk.Label(
            frame,
            textvariable=self.suggestion_var,
            font=('Poppins', 12, 'italic'),
            fg='blue',
            bg='#ffffff'
        )
        self.suggestion_label.pack(pady=5)

        self.suggestion_frame = tk.Frame(frame, bg='#ffffff')
        self.suggestion_frame.pack(pady=5)

        button_frame = tk.Frame(frame, bg='#ffffff')
        button_frame.pack(pady=20)

        autocomplete_button = ttk.Button(button_frame, text='Autocomplete ✨', command=self.autocomplete)
        autocomplete_button.grid(row=0, column=0, padx=10)

        exit_button = ttk.Button(button_frame, text='Exit ❌', command=self.root.quit)
        exit_button.grid(row=0, column=1, padx=10)

    def on_type(self, event):
        text = self.input_var.get()
        words = text.strip().lower().split()

        if not text.endswith(' '):
            self.suggestion_var.set('')
            self.error_var.set('')
            self.update_suggestions([])
            return

        if words:
            last_word = words[-1]
            corrected_word = check_spelling(last_word)
            self.error_var.set(f'Did you mean: {corrected_word}?') if corrected_word else self.error_var.set('')

            if len(words) == 1:
                suggestions = self.model.next_word(words[0])
            else:
                suggestions = self.model.next_word((words[-2], words[-1]))

            self.suggestion_var.set(', '.join(suggestions[:5]) if suggestions else 'No suggestions')
            self.update_suggestions(suggestions[:5])
        else:
            self.suggestion_var.set('')
            self.error_var.set('')
            self.update_suggestions([])

    def update_suggestions(self, suggestions):
        for widget in self.suggestion_frame.winfo_children():
            widget.destroy()

        for suggestion in suggestions:
            button = tk.Button(
                self.suggestion_frame,
                text=suggestion,
                font=('Poppins', 11),
                fg='blue',
                cursor='hand2',
                bd=0,
                bg='#ffffff',
                activebackground='#f0f0f0',
                command=lambda word=suggestion: self._apply_suggestion(word)
            )
            button.pack(side=tk.LEFT, padx=4)

    def _apply_suggestion(self, word):
        current_text = self.input_var.get().strip()
        if not current_text.endswith(' '):
            current_text += ' '
        self.input_var.set(f'{current_text}{word} ')
        self.input_entry.icursor(tk.END)
        self.update_suggestions([])

    def autocomplete(self):
        suggestions = self.suggestion_var.get().split(', ')
        if suggestions and suggestions[0] != 'No suggestions':
            current_text = self.input_var.get().strip()
            if not current_text.endswith(' '):
                current_text += ' '
            self.input_var.set(f'{current_text}{suggestions[0]} ')
            self.input_entry.icursor(tk.END)
            self.suggestion_var.set('')
            self.update_suggestions([])

    def _start_blinking(self):
        current_color = self.suggestion_label.cget('foreground')
        next_color = 'blue' if current_color == 'purple' else 'purple'
        self.suggestion_label.config(foreground=next_color)
        self.root.after(500, self._start_blinking)


def run_app(train_data_path='t1.txt'):
    root = tk.Tk()
    root.withdraw()

    model = MarkovModel()
    try:
        model.train(train_data_path)
    except FileNotFoundError:
        messagebox.showerror('File Error', f"The file '{train_data_path}' was not found. Please check the path.")
        return

    messagebox.showinfo('Training Complete', 'Training completed successfully!')

    root.deiconify()
    root.title('Markov Text Predictor')
    root.geometry('750x500')
    root.configure(bg='#f9fafb')

    MarkovTextPredictorApp(root, model)
    root.mainloop()
