import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os

class QuizGUI:
    def __init__(self, root, question_bank, scoring_system, on_answer_callback):
        self.root = root
        self.question_bank = question_bank
        self.scoring = scoring_system
        self.on_answer_callback = on_answer_callback

        self.root.title("Programming Language Quiz Game")
        self.root.geometry("720x640")
        self.root.resizable(True, True)
        
        # Setup background image
        self._setup_background()
        self.root.bind("<Configure>", self._on_resize)

        # Current question data
        self.current_questions = []
        self.current_question_index = 0
        self.current_lesson = ""

        self._setup_ui()

    def _setup_background(self):
       
        # Get the project root directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        bg_path = os.path.join(current_dir, "assets", "bg1.jpg")
        
        # Create background image if it doesn't exist
        if not os.path.exists(bg_path):
            self._create_background_image(bg_path)
        
        try:
            # Load and set background image
            self.bg_image_original = Image.open(bg_path)
            self.bg_image = self.bg_image_original.resize((720, 640), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
            
            # Create a label with the background image as the root's background
            self.bg_label = tk.Label(self.root, image=self.bg_photo)
            self.bg_label.image = self.bg_photo  # Keep a reference
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            self.bg_label.lower()  # Send to back
            
        except Exception as e:
            print(f"Warning: Could not load background image: {e}")
            self.root.configure(bg="#1e3a8a")

    def _on_resize(self, event):
        if event.widget != self.root:
            return

        width = max(event.width, 1)
        height = max(event.height, 1)
        self._resize_background(width, height)

    def _resize_background(self, width, height):
        if not hasattr(self, 'bg_image_original'):
            return

        try:
            resized = self.bg_image_original.resize((width, height), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(resized)
            self.bg_label.config(image=self.bg_photo)
            self.bg_label.image = self.bg_photo
        except Exception:
            pass

    def _create_background_image(self, filepath):
       
        try:
            from PIL import ImageDraw
            width, height = 720, 640
            img = Image.new('RGB', (width, height), color='white')
            pixels = img.load()
            
            # Create gradient from dark blue to light blue
            for y in range(height):
                r = int(30 + (224 - 30) * (y / height))
                g = int(58 + (242 - 58) * (y / height))
                b = int(138 + (254 - 138) * (y / height))
                
                for x in range(width):
                    pixels[x, y] = (r, g, b)
            
            # Add decorative circles
            draw = ImageDraw.Draw(img, 'RGBA')
            circle_color = (255, 255, 255, 20)
            draw.ellipse([50, 30, 150, 130], fill=circle_color)
            draw.ellipse([600, 500, 700, 600], fill=circle_color)
            draw.ellipse([650, 100, 750, 200], fill=circle_color)
            
            # Save image
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            img.save(filepath)
        except Exception as e:
            print(f"Warning: Could not create background image: {e}")

    def _setup_ui(self):
        # Top bar with back button and title
        self.top_bar = tk.Frame(self.root, bg="#1e3a8a")
        self.top_bar.pack(fill=tk.X)

        self.back_button = tk.Button(self.top_bar, text="← Back", command=self._on_back,
                                     font=("Arial", 10, "bold"), bg="#f59e0b", fg="white", padx=12, pady=8,
                                     relief=tk.FLAT, cursor="hand2")
        self.back_button.pack(side=tk.LEFT, padx=10, pady=8)
        self._bind_hover(self.back_button, "#f59e0b", "#e8960b")
        self.back_button.pack_forget()

        self.title_label = tk.Label(self.top_bar, text=" Programming Language Quiz Game",
                                   font=("Arial", 20, "bold"), bg="#1e3a8a", fg="#FFFFFF")
        self.title_label.pack(side=tk.LEFT, padx=20, pady=10)

        # Welcome message
        self.welcome_label = tk.Label(self.root, text="Test your knowledge of programming languages!\nSelect a lesson to begin.",
                                    font=("Arial", 13), bg="#FFFFFF", fg="#1e3a8a", justify=tk.CENTER, pady=10)
        self.welcome_label.pack(pady=15)

        # Lesson selection
        self.lesson_frame = tk.Frame(self.root, bg="#FFFFFF")
        self.lesson_frame.pack(pady=15)

        tk.Label(self.lesson_frame, text=" Choose a Lesson:", font=("Arial", 11, "bold"), bg="#FFFFFF", fg="#1e3a8a").pack(side=tk.LEFT, padx=5)
        self.lesson_var = tk.StringVar()
        self.lesson_combo = ttk.Combobox(self.lesson_frame, textvariable=self.lesson_var,
                                        values=self.question_bank.get_lessons(), state="readonly",
                                        font=("Arial", 10), width=25)
        self.lesson_combo.pack(side=tk.LEFT, padx=10)
        self.lesson_combo.bind("<<ComboboxSelected>>", self._on_lesson_selected)

        # Start button
        self.start_button = tk.Button(self.lesson_frame, text="▶ Start Quiz", command=self._start_quiz,
                                    font=("Arial", 11, "bold"), bg="#10b981", fg="white", padx=20, pady=6,
                                    relief=tk.FLAT, cursor="hand2", state=tk.DISABLED)
        self.start_button.pack(side=tk.LEFT, padx=10)
        self._bind_hover(self.start_button, "#10b981", "#059669")

        # Progress and Score frame
        self.stats_frame = tk.Frame(self.root, bg="#f3f4f6", relief=tk.FLAT)
        self.stats_frame.pack(pady=12, padx=20, fill=tk.X)

        self.progress_label = tk.Label(self.stats_frame, text="Progress: 0% (0/0)",
                                     font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#d97706")
        self.progress_label.pack(side=tk.LEFT, padx=10, pady=8)

        self.progress_bar = ttk.Progressbar(self.stats_frame, length=300, mode='determinate', maximum=100)
        self.progress_bar.pack(side=tk.LEFT, padx=10, pady=8, fill=tk.X, expand=True)

        self.score_label = tk.Label(self.stats_frame, text="Score: 0 pts",
                                  font=("Arial", 10, "bold"), bg="#f3f4f6", fg="#1f48d0")
        self.score_label.pack(side=tk.LEFT, padx=10, pady=8)

        # Question frame
        self.question_frame = tk.Frame(self.root, bg="white", relief=tk.FLAT)
        self.question_frame.pack_forget()

        self.question_label = tk.Label(self.question_frame, text="",
                                     font=("Arial", 14, "bold"), wraplength=600, justify=tk.LEFT,
                                     bg="white", anchor=tk.W, padx=15, pady=12)
        self.question_label.pack(fill=tk.X, pady=10)

        # Options
        self.options_frame = tk.Frame(self.question_frame, bg="white")
        self.options_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        self.option_buttons = []
        self.option_var = tk.IntVar()

        for i in range(4):
            rb = tk.Radiobutton(self.options_frame, text="", variable=self.option_var,
                              value=i, font=("Arial", 11), anchor=tk.W, justify=tk.LEFT,
                              bg="white", activebackground="#eff6ff", selectcolor="#b6ccee", 
                              padx=12, pady=8, relief=tk.FLAT)
            rb.pack(anchor=tk.W, pady=4, fill=tk.X, ipady=6)
            self.option_buttons.append(rb)

        # Button frame
        self.button_frame = tk.Frame(self.root, bg="#FFFFFF")
        self.button_frame.pack_forget()

        # Submit button
        self.submit_button = tk.Button(self.button_frame, text=" Submit Answer",
                                     command=self._submit_answer, font=("Arial", 11, "bold"),
                                     bg="#3b82f6", fg="white", padx=25, pady=10, relief=tk.FLAT, 
                                     cursor="hand2", state=tk.DISABLED)
        self.submit_button.pack(side=tk.LEFT, padx=10, pady=10)
        self._bind_hover(self.submit_button, "#3b82f6", "#2563eb")

        # Next button (initially hidden)
        self.next_button = tk.Button(self.button_frame, text="→ Next Question",
                                   command=self._next_question, font=("Arial", 11, "bold"),
                                   bg="#8b5cf6", fg="white", padx=25, pady=10, relief=tk.FLAT,
                                   cursor="hand2")
        self.next_button.pack(side=tk.LEFT, padx=10, pady=10)
        self._bind_hover(self.next_button, "#8b5cf6", "#7c3aed")
        self.next_button.pack_forget()

        # Feedback
        self.feedback_label = tk.Label(self.root, text="", font=("Arial", 11, "bold"),
                                     bg="#FFFFFF", fg="#16a34a", wraplength=600, justify=tk.CENTER, pady=8)
        self.feedback_label.pack(pady=8)

        # Bind keyboard shortcuts
        self.root.bind("<Return>", lambda e: self._on_enter_key())

    def _on_back(self):
        if self.question_frame.winfo_ismapped():
            if not messagebox.askyesno("Go Back", "Return to lesson selection? Your current quiz progress will be lost."):
                return
        self._restart_quiz()

    def _bind_hover(self, button, normal_color, hover_color):
       
        def on_enter(e):
            button.config(bg=hover_color)
        
        def on_leave(e):
            button.config(bg=normal_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def _on_enter_key(self):
        """Handle Enter key press"""
        if self.submit_button.winfo_ismapped() and self.submit_button.cget('state') == 'normal':
            self._submit_answer()
        elif self.next_button.winfo_ismapped():
            self._next_question()

    def _on_lesson_selected(self, event):
        lesson = self.lesson_var.get()
        if lesson:
            self.current_lesson = lesson
            self.current_questions = self.question_bank.get_questions(lesson)
            self.start_button.config(state=tk.NORMAL)
            self.welcome_label.config(text=f"Ready to start {lesson}? Click 'Start Quiz' to begin!")
            if not self.back_button.winfo_ismapped():
                self.back_button.pack(side=tk.LEFT)

    def _start_quiz(self):
        if not self.current_questions:
            messagebox.showwarning("Warning", "Please select a lesson first!")
            return
        self.current_question_index = 0
        self.scoring.reset()
        self.welcome_label.pack_forget()
        self.lesson_frame.pack_forget()
        self.stats_frame.pack(pady=10)
        self.question_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        self.button_frame.pack(pady=10)
        self._show_question()

    def _show_question(self):
        if self.current_question_index < len(self.current_questions):
            question_data = self.current_questions[self.current_question_index]
            self.question_label.config(text=f"Question {self.current_question_index + 1} of {len(self.current_questions)}:\n\n{question_data['question']}")

            for i, option in enumerate(question_data['options']):
                self.option_buttons[i].config(text=f"{chr(65+i)}. {option}")

            self.option_var.set(-1)  # No selection
            self.submit_button.config(state=tk.NORMAL)
            self.feedback_label.config(text="")

            if not self.submit_button.winfo_ismapped():
                self.submit_button.pack(side=tk.LEFT, padx=10)
            self.next_button.pack_forget()

            self._update_progress()
        else:
            self._show_results()

    def _submit_answer(self):
        selected = self.option_var.get()
        if selected == -1:
            messagebox.showwarning("Warning", "Please select an answer!")
            return

        question_data = self.current_questions[self.current_question_index]
        is_correct = selected == question_data['correct']

        self.scoring.answer_question(is_correct)
        self.on_answer_callback(is_correct, question_data['options'][question_data['correct']])

        self.submit_button.pack_forget()
        self.next_button.pack(side=tk.LEFT, padx=10)

    def _next_question(self):
        self.current_question_index += 1
        self._show_question()

    def _show_results(self):
        results = self.scoring.get_results_summary()

        if results['grade'] == 'A':
            encouragement = "Excellent work!  "
        elif results['grade'] == 'B':
            encouragement = "Good effort! "
        elif results['grade'] == 'C':
            encouragement = "Nice try! Practice more to master these concepts!"
        elif results['grade'] == 'D':
            encouragement = "Keep trying! Every expert was once a beginner!"
        else:
            encouragement = "Don't give up! Review the material and try again! "

        result_text = f"""Quiz Complete!

 Score: {results['score']} points
 Correct Answers: {results['correct']}/{results['total']}
 Percentage: {results['percentage']:.1f}%
 Grade: {results['grade']}

{encouragement}"""

        messagebox.showinfo("Quiz Results", result_text)

        restart = messagebox.askyesno("Restart", "Would you like to take another quiz?")
        if restart:
            self._restart_quiz()
        else:
            self.root.quit()

    def _restart_quiz(self):
        # Reset UI
        self.question_frame.pack_forget()
        self.button_frame.pack_forget()
        self.feedback_label.config(text="")
        self.welcome_label.pack(pady=15)
        self.lesson_frame.pack(pady=15)
        self.start_button.config(state=tk.DISABLED)
        self.lesson_var.set("")
        self.current_lesson = ""
        self.back_button.pack_forget()
        self.welcome_label.config(text="Test your knowledge of programming languages!\nSelect a lesson to begin.")
        self.progress_label.config(text="Progress: 0% (0/0)")
        self.score_label.config(text="Score: 0 pts")
        self.progress_bar['value'] = 0

    def _update_progress(self):
        progress = self.scoring.get_progress()
        current_step = min(self.current_question_index + 1, len(self.current_questions))
        self.progress_label.config(text=f"Progress: {progress:.1f}% ({current_step}/{len(self.current_questions)})")
        self.score_label.config(text=f"Score: {self.scoring.get_score()} pts")
        self.progress_bar['value'] = progress

    def show_feedback(self, is_correct, correct_answer):
        if is_correct:
            self.feedback_label.config(text=" Correct! Well done! ", fg="#32CD32")
        else:
            self.feedback_label.config(text=f" Incorrect. The correct answer is: {correct_answer}\nDon't worry, keep learning! ", fg="#FF4500")