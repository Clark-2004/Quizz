# Programming Language Quiz Game

A GUI-based quiz game built with Python and Tkinter that tests knowledge of programming languages. Features multiple-choice questions, scoring, progress tracking, and lesson management.

## Features

- Interactive GUI using Tkinter with lesson selection and clear layout
- Multiple-choice questions grouped into lessons with at least 10 questions per lesson
- Real-time scoring and progress tracking with percentage, score, and grade
- Visual progress bar and user-friendly lesson feedback
- Lesson completion tracking to show the last finished lesson
- Results summary with detailed score, correct count, percentage, and grade
- Modular design with separate modules for the quiz engine, question bank, GUI, and scoring logic

## Rubric Alignment

- Functionality: Program runs correctly and delivers multiple-choice quiz flow
- GUI Design: Clear interface, buttons, labels, progress bar, and lesson guidance
- Code Quality: Modular structure, readable code, comments, and separate responsibilities
- Quiz Logic: Accurate scoring, question validation, and end-of-quiz summary
- Creativity & Features: Lesson tracking, restart option, and enhanced UX elements
- Documentation: Project README explains setup, usage, structure, and rubric mapping

## Requirements

- Python 3.6+
- Tkinter (included with Python)
- Pillow>=9.0.0 (for background image processing)

## Installation

1. Clone or download the project
2. Install dependencies: `pip install -r requirements.txt`
3. Run the main script: `python src/quiz_game.py`

## Usage

1. Launch the application
2. Select a lesson from the dropdown menu
3. Click "Start Quiz" to begin
4. Answer the multiple-choice questions
5. View immediate feedback and progress
6. See final results with score, percentage, and grade
7. Choose to restart or exit

## Project Structure

```
cspc11 finals/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── assets/                   # Generated assets (background images created automatically)
└── src/                      # Source code
    ├── quiz_game.py          # Main application entry point
    ├── gui.py                # GUI components and interface
    ├── question_bank.py      # Question data and lesson management
    └── scoring.py            # Scoring and progress tracking logic
```

## Features

- **Interactive GUI**: Modern Tkinter interface with responsive design
- **Lesson Management**: Multiple programming language lessons with organized questions
- **Real-time Scoring**: 10 points per correct answer with progress tracking
- **Visual Feedback**: Immediate feedback on answers with correct/incorrect indicators
- **Progress Tracking**: Visual progress bar and percentage completion
- **Grade Calculation**: Letter grades (A-F) based on performance
- **Modular Architecture**: Separated concerns for maintainability
- **Responsive Design**: Background resizes with window changes

If custom sound files are not found, the app will use default system beeps.

**Recommended Sounds:**
- **Congrats Sound**: [Anime Congratulation Sound](https://www.myinstants.com/en/instant/congratulation-animeeeee-88477/) - Download and save as `congrats.wav`

**How to add custom sounds:**
1. Download your preferred sound effects as .wav files
2. Rename them to match the filenames above
3. Place them in the `assets/` folder
4. Restart the quiz application

## Project Structure

- `src/quiz_game.py`: Main application file
- `src/question_bank.py`: Question data and management
- `src/gui.py`: GUI components
- `src/scoring.py`: Scoring and progress logic
- `README.md`: This file
- `requirements.txt`: Dependencies

## Development

This project demonstrates:
- GUI programming with Tkinter
- Modular code structure
- Data management for quiz questions
- Event-driven programming
- User interface design principles