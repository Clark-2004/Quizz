class QuestionBank:
    def __init__(self):
        self.lessons = {
            'Lesson 1: Programming Languages': self._get_lesson1_questions(),
            'Lesson 2: Rationale for Studying PLs': self._get_lesson2_questions(),
            'Lesson 5: Basic Syntax and Semantics': self._get_lesson3_questions(),
            'Lesson 1: Block Structure in Programming': self._get_lesson4_questions(),
        }

    def get_lessons(self):
        return list(self.lessons.keys())

    def get_questions(self, lesson_name):
        return self.lessons.get(lesson_name, [])

    def _get_lesson1_questions(self):
        # Based on Lesson-1.pptx: Programming Languages
        return [
            {
                'question': 'What is a computer program often compared to in everyday life?',
                'options': ['A recipe', 'A blueprint', 'A map', 'A dictionary'],
                'correct': 0
            },
            {
                'question': 'What are the grammatical rules of a programming language called?',
                'options': ['Syntax', 'Semantics', 'Paradigm', 'Compilation'],
                'correct': 0
            },
            {
                'question': 'When were the first programming languages developed?',
                'options': ['1950s', '1940s', '1960s', '1970s'],
                'correct': 0
            },
            {
                'question': 'Which generation of programming language uses machine language that the computer understands directly?',
                'options': ['First Generation', 'Second Generation', 'Third Generation', 'Fourth Generation'],
                'correct': 0
            },
            {
                'question': 'What type of language replaced binary operation codes with symbolic operation codes?',
                'options': ['Assembly language', 'Machine language', 'High-level language', 'Query language'],
                'correct': 0
            },
            {
                'question': 'What is the name of the system program that translates source code into object code?',
                'options': ['Compiler', 'Interpreter', 'Assembler', 'Linker'],
                'correct': 0
            },
            {
                'question': 'Which of the following is a Fourth Generation Language (4GL) feature?',
                'options': ['Query languages used with databases', 'Direct memory addressing', 'Binary operation codes', 'Symbolic instruction sets'],
                'correct': 0
            },
            {
                'question': 'Which programming paradigm is the C language associated with?',
                'options': ['Imperative Programming', 'Object-Oriented Programming', 'Logic Programming', 'Functional Programming'],
                'correct': 0
            },
            {
                'question': 'Which was the first purely object-oriented programming language developed by Xerox in the mid-1970s?',
                'options': ['Smalltalk', 'Simula', 'C++', 'Java'],
                'correct': 0
            },
            {
                'question': 'What major advantage does Java have over C++?',
                'options': ['Eliminates many of C++\'s problematic features', 'Runs faster than C++', 'Uses binary codes directly', 'Does not require a compiler'],
                'correct': 0
            },
        ]

    def _get_lesson2_questions(self):
        # Based on Lesson-2.pptx: Rationale for Studying Programming Languages
        return [
            {
                'question': 'Which of the following is a reason to study concepts of programming languages?',
                'options': ['Increased capacity to express programming concepts', 'Learning only one language deeply', 'Avoiding the use of compilers', 'Focusing only on hardware'],
                'correct': 0
            },
            {
                'question': 'Which is considered the most important language evaluation criterion?',
                'options': ['Readability', 'Writability', 'Reliability', 'Cost'],
                'correct': 0
            },
            {
                'question': 'What does orthogonality in a programming language mean?',
                'options': ['A small number of constructs can generate many structures with context-independent meaning', 'The language has many complex features', 'The language runs very fast', 'It supports object-oriented programming'],
                'correct': 0
            },
            {
                'question': 'Which language evaluation criterion refers to a program performing correctly under all conditions?',
                'options': ['Reliability', 'Writability', 'Readability', 'Portability'],
                'correct': 0
            },
            {
                'question': 'Which implementation method translates a high-level program directly into machine code?',
                'options': ['Compilation', 'Interpretation', 'Hybrid', 'Assembly'],
                'correct': 0
            },
            {
                'question': 'What is a characteristic of pure interpretation?',
                'options': ['Slow execution speed', 'Fast execution speed', 'No translation needed at all', 'Requires only machine code'],
                'correct': 0
            },
            {
                'question': 'Which of the following is listed as a programming domain?',
                'options': ['Artificial intelligence', 'Hardware design', 'Network cabling', 'Database administration'],
                'correct': 0
            },
            {
                'question': 'What does the "cost" criterion in language evaluation include?',
                'options': ['Programmer training and software creation', 'Number of keywords only', 'Speed of internet connection', 'Memory capacity of the computer'],
                'correct': 0
            },
            {
                'question': 'Which skill involves applying general rules to specific problems to come up with logical answers?',
                'options': ['Deductive Reasoning', 'Oral Expression', 'Written Comprehension', 'Information Organization'],
                'correct': 0
            },
            {
                'question': 'What is a hybrid implementation system characterized by?',
                'options': ['Small translation cost and medium execution speed', 'No translation and fast execution', 'Full compilation to machine code', 'Pure interpretation with no compilation'],
                'correct': 0
            },
        ]

    def _get_lesson3_questions(self):
        # Based on Lesson-5.pdf: Module 3 - Basic Syntax and Semantics
        return [
            {
                'question': 'In programming, what does "semantics" refer to?',
                'options': ['The meaning of your program', 'The grammar rules of the language', 'The speed of execution', 'The type of variables used'],
                'correct': 0
            },
            {
                'question': 'What is each line of code in a Python program called?',
                'options': ['Statement', 'Expression', 'Comment', 'Module'],
                'correct': 0
            },
            {
                'question': 'What symbol is used in Python to continue a statement onto the next line?',
                'options': ['\\', '/', '#', '&'],
                'correct': 0
            },
            {
                'question': 'What does the pound sign (#) indicate in Python?',
                'options': ['A comment', 'A keyword', 'An operator', 'A module import'],
                'correct': 0
            },
            {
                'question': 'In Python, what are reserved words that cannot be used as variable names called?',
                'options': ['Keywords', 'Literals', 'Operators', 'Delimiters'],
                'correct': 0
            },
            {
                'question': 'What is a Python module?',
                'options': ['A Python file containing elements to help work on a certain problem', 'A single line of code', 'A type of loop', 'A built-in data type'],
                'correct': 0
            },
            {
                'question': 'What does the input() function in Python return?',
                'options': ['A string, regardless of what the user types', 'An integer always', 'A float always', 'A boolean value'],
                'correct': 0
            },
            {
                'question': 'In Python, what is the "=" symbol used for?',
                'options': ['Assignment operator', 'Equality comparison', 'Mathematical addition', 'String concatenation'],
                'correct': 0
            },
            {
                'question': 'What are fixed values used directly in a program (e.g., 123 or 3.14) called?',
                'options': ['Literals', 'Variables', 'Keywords', 'Modules'],
                'correct': 0
            },
            {
                'question': 'What type of error occurs when Python cannot translate your code due to malformed syntax?',
                'options': ['SyntaxError', 'RuntimeError', 'LogicError', 'ValueError'],
                'correct': 0
            },
        ]

    def _get_lesson4_questions(self):
        # Based on LESSON-1-BLOCK-STRUCTURE-SENT__1_.pptx: Block Structure in Programming
        return [
            {
                'question': 'What is a block structure in programming?',
                'options': ['A group of code statements that execute together', 'A single variable declaration', 'A type of loop only', 'A method of sorting data'],
                'correct': 0
            },
            {
                'question': 'In which programming language was block structure first introduced?',
                'options': ['ALGOL (1960s)', 'C (1970s)', 'Java (1990s)', 'Python (2000s)'],
                'correct': 0
            },
            {
                'question': 'Which delimiters are used for blocks in C++ and Java?',
                'options': ['Curly braces { }', 'Parentheses ( )', 'Square brackets [ ]', 'Indentation'],
                'correct': 0
            },
            {
                'question': 'What does "scope" determine in a program?',
                'options': ['Where a variable can be accessed', 'How fast a program runs', 'The number of functions allowed', 'The size of memory used'],
                'correct': 0
            },
            {
                'question': 'Which type of scope is available throughout the entire program?',
                'options': ['Global scope', 'Local scope', 'Static scope', 'Dynamic scope'],
                'correct': 0
            },
            {
                'question': 'What is stored in the Stack memory?',
                'options': ['Local variables and function calls', 'Dynamically allocated memory', 'Global constants only', 'Source code'],
                'correct': 0
            },
            {
                'question': 'What is the key difference between a procedure and a function?',
                'options': ['Functions return values; procedures do not', 'Procedures are faster than functions', 'Functions cannot have parameters', 'Procedures use more memory'],
                'correct': 0
            },
            {
                'question': 'What is a recursive function?',
                'options': ['A function that calls itself', 'A function with no parameters', 'A function that modifies global variables', 'A function that never returns a value'],
                'correct': 0
            },
            {
                'question': 'What is the main advantage of "pass by reference" over "pass by value"?',
                'options': ['Saves memory and allows modification of the original variable', 'Prevents any changes to variables', 'Is safer for primitive data types', 'Always creates a copy of data'],
                'correct': 0
            },
            {
                'question': 'Which of the following is a best practice in block structuring?',
                'options': ['Keep functions small and focused', 'Write as few comments as possible', 'Use inconsistent indentation for variety', 'Avoid using modular code'],
                'correct': 0
            },
        ]