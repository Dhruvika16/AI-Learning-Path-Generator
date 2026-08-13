# ------------------ CAREER DATA ------------------

career_data = {

"Data Scientist": {
"required_skills": [
"Python","Statistics","Data Cleaning","Data Visualization",
"SQL","Machine Learning","Deep Learning","NLP"
],
"courses": {
"Python": "Python for Data Science",
"Machine Learning": "Machine Learning by Andrew Ng",
"Deep Learning": "Deep Learning Specialization"
}
},

"Artificial Intelligence Engineer": {
"required_skills": [
"Python","Linear Algebra","Probability","Machine Learning",
"Neural Networks","Deep Learning","Computer Vision","NLP"
],
"courses": {
"Python": "Python Programming",
"Machine Learning": "AI Foundations",
"Deep Learning": "Deep Learning Specialization"
}
},

"Web Developer": {
"required_skills": [
"HTML","CSS","JavaScript","React","Node.js",
"REST APIs","Database","Deployment"
],
"courses": {
"HTML": "HTML & CSS Bootcamp",
"JavaScript": "JavaScript Complete Guide",
"React": "React Developer Course"
}
},

"Data Analyst": {
"required_skills": [
"Excel","SQL","Python","Data Visualization",
"Statistics","Power BI","Tableau"
],
"courses": {
"Excel": "Excel for Data Analysis",
"SQL": "SQL for Data Science",
"Power BI": "Power BI Dashboard Course"
}
},

# ✅ ADDITIONAL DOMAINS

"Machine Learning Engineer": {
"required_skills": ["Python","Machine Learning","Deep Learning","Statistics","SQL"],
"courses": {"Machine Learning": "ML Course"}
},

"Software Developer": {
"required_skills": ["Java","C++","Data Structures","Algorithms","OOP Concepts"],
"courses": {"Java": "Java Programming"}
},

"Cloud Engineer": {
"required_skills": ["AWS","Docker","Kubernetes","CI/CD","Linux"],
"courses": {"AWS": "AWS Course"}
},

"DevOps Engineer": {
"required_skills": ["Docker","Kubernetes","CI/CD","Git","Linux"],
"courses": {"Docker": "Docker Course"}
},

"UI/UX Designer": {
"required_skills": ["Design Principles","Figma","Wireframing","User Research"],
"courses": {"Figma": "UI/UX Course"}
},

"Game Developer": {
"required_skills": ["C++","Unity","Game Physics","Graphics"],
"courses": {"Unity": "Game Dev Course"}
},

"Blockchain Developer": {
"required_skills": ["Blockchain Basics","Solidity","Cryptography"],
"courses": {"Solidity": "Blockchain Course"}
},

"Big Data Engineer": {
"required_skills": ["Hadoop","Spark","Python","SQL"],
"courses": {"Spark": "Big Data Course"}
},

"AI Researcher": {
"required_skills": ["Python","Deep Learning","Math","NLP"],
"courses": {"Deep Learning": "DL Specialization"}
}

}

# ------------------ ALL DOMAINS ------------------

all_domains = list(career_data.keys())


# ------------------ ALL SKILLS ------------------

all_skills = [
"Python","Java","C","C++","JavaScript","Data Structures","Algorithms","OOP Concepts","HTML","CSS","React","Node.js","MySQL","MongoDB",
"Git","Linux","Docker","AWS","Statistics","Data Cleaning",
"Data Visualization","SQL","Excel","Power BI","Tableau",
"Machine Learning","Deep Learning","Neural Networks","NLP","Computer Vision",
"Firebase","Kubernetes","CI/CD"
]


# ------------------ LEVEL-WISE QUESTION BANKS ------------------
# Each level has 20 question templates. Every time a quiz is generated,
# 10 are picked at RANDOM (no repeats within that attempt) from each
# bank of 20 -> so the same skill gives a different set of 10 questions
# almost every time you take the quiz again, instead of always showing
# the same fixed list. See generate_quiz_for_skill() in app.py.

beginner_questions = [
{
"question": "What is {skill}?",
"options": ["A skill used in technology","A type of food","A musical instrument","A sport"],
"answer": "A skill used in technology"
},
{
"question": "{skill} is generally categorized as a?",
"options": ["Technical skill","Cooking skill","Painting skill","Dance skill"],
"answer": "Technical skill"
},
{
"question": "Which group of people usually starts learning {skill} first?",
"options": ["Beginners","Retirees only","Toddlers","None of these"],
"answer": "Beginners"
},
{
"question": "{skill} is taught in which type of courses?",
"options": ["Technical courses","Cooking classes","Dance classes","Art classes"],
"answer": "Technical courses"
},
{
"question": "What should you focus on first before learning {skill}?",
"options": ["Understanding the basics","Skipping the fundamentals","Avoiding practice","Nothing in particular"],
"answer": "Understanding the basics"
},
{
"question": "{skill} is mostly used in which kind of field?",
"options": ["Technology","Agriculture","Fashion","Sports"],
"answer": "Technology"
},
{
"question": "Is {skill} useful for students?",
"options": ["Yes","No","Never","Rarely"],
"answer": "Yes"
},
{
"question": "{skill} basics typically include?",
"options": ["Core concepts","Random facts","Unrelated topics","Nothing"],
"answer": "Core concepts"
},
{
"question": "Which resource is good for learning {skill} initially?",
"options": ["Beginner tutorials","Advanced research papers","Random videos","None"],
"answer": "Beginner tutorials"
},
{
"question": "{skill} is considered a?",
"options": ["Foundational skill","Useless skill","Outdated skill","Banned skill"],
"answer": "Foundational skill"
},
{
"question": "Why do learners usually start with {skill}?",
"options": ["To build a strong base","To skip basics","To avoid practice","No particular reason"],
"answer": "To build a strong base"
},
{
"question": "{skill} is typically introduced at which stage of learning?",
"options": ["Early learning stage","Final stage only","Never","Random stage"],
"answer": "Early learning stage"
},
{
"question": "What kind of skill is {skill}?",
"options": ["Practical skill","Imaginary skill","Mythical skill","Useless skill"],
"answer": "Practical skill"
},
{
"question": "{skill} helps build which kind of foundation?",
"options": ["Technical foundation","Artistic foundation","Musical foundation","None"],
"answer": "Technical foundation"
},
{
"question": "Beginners mainly use {skill} to?",
"options": ["Learn the fundamentals","Skip learning","Avoid practice","Ignore concepts"],
"answer": "Learn the fundamentals"
},
{
"question": "{skill} is best learned with?",
"options": ["Consistent practice","No effort at all","Random guessing","Avoiding practice"],
"answer": "Consistent practice"
},
{
"question": "{skill} is a part of which learning path?",
"options": ["Technical learning path","Cooking path","Music path","Sports path"],
"answer": "Technical learning path"
},
{
"question": "{skill} is suitable for which level of learners initially?",
"options": ["Beginner level","Expert level only","No one","Random level"],
"answer": "Beginner level"
},
{
"question": "What does learning {skill} require at the start?",
"options": ["Patience and practice","No effort","Avoidance","Random guesses"],
"answer": "Patience and practice"
},
{
"question": "{skill} is generally introduced through?",
"options": ["Tutorials and courses","Random experiments","Guesswork","None"],
"answer": "Tutorials and courses"
},
]

intermediate_questions = [
{
"question": "{skill} is commonly combined with which other resources?",
"options": ["Tools and frameworks","Random objects","Nothing","Unrelated skills"],
"answer": "Tools and frameworks"
},
{
"question": "How is {skill} usually applied in real projects?",
"options": ["Through hands-on practice","Through theory only","It is never applied","Randomly"],
"answer": "Through hands-on practice"
},
{
"question": "Which factor improves your proficiency in {skill}?",
"options": ["Regular practice","Avoiding practice","Ignoring mistakes","None of these"],
"answer": "Regular practice"
},
{
"question": "{skill} is often tested in?",
"options": ["Technical interviews","Cooking shows","Art competitions","None of these"],
"answer": "Technical interviews"
},
{
"question": "{skill} helps professionals to?",
"options": ["Solve real-world problems","Avoid responsibilities","Skip tasks","None of these"],
"answer": "Solve real-world problems"
},
{
"question": "At an intermediate level, {skill} is mainly used for?",
"options": ["Building practical projects","Avoiding projects","Random tasks","Nothing"],
"answer": "Building practical projects"
},
{
"question": "{skill} is frequently compared with?",
"options": ["Similar tools and technologies","Unrelated hobbies","Random subjects","Nothing"],
"answer": "Similar tools and technologies"
},
{
"question": "Which is a common challenge while applying {skill}?",
"options": ["Debugging issues","There are no challenges","Random luck","None of these"],
"answer": "Debugging issues"
},
{
"question": "{skill} is essential while working on?",
"options": ["Team projects","Unrelated hobbies","Random tasks","Nothing"],
"answer": "Team projects"
},
{
"question": "How do professionals typically improve at {skill}?",
"options": ["By working on real projects","By avoiding practice","By guessing","None of these"],
"answer": "By working on real projects"
},
{
"question": "{skill} usage increases efficiency in which area?",
"options": ["Workflow and processes","Unrelated hobbies","Random areas","None"],
"answer": "Workflow and processes"
},
{
"question": "Which kind of role demands intermediate knowledge of {skill}?",
"options": ["Technical roles","Non-technical roles only","No role at all","Random role"],
"answer": "Technical roles"
},
{
"question": "{skill} is best demonstrated through?",
"options": ["Practical projects","Verbal claims only","Avoiding practice","None"],
"answer": "Practical projects"
},
{
"question": "What helps in mastering {skill} faster?",
"options": ["Solving real problems","Avoiding challenges","Skipping practice","None of these"],
"answer": "Solving real problems"
},
{
"question": "{skill} is often integrated with?",
"options": ["Other technical tools","Unrelated subjects","Nothing","Random items"],
"answer": "Other technical tools"
},
{
"question": "Intermediate learners use {skill} to?",
"options": ["Build functional solutions","Avoid solving problems","Ignore best practices","None"],
"answer": "Build functional solutions"
},
{
"question": "{skill} application is usually evaluated through?",
"options": ["Project outcomes","Random luck","Guesswork","None of these"],
"answer": "Project outcomes"
},
{
"question": "Which approach helps apply {skill} effectively?",
"options": ["Structured practice","Random guessing","No practice","Avoidance"],
"answer": "Structured practice"
},
{
"question": "{skill} is especially useful when collaborating on?",
"options": ["Group projects","Unrelated hobbies","Nothing","Random tasks"],
"answer": "Group projects"
},
{
"question": "At this stage, {skill} knowledge is mainly applied to?",
"options": ["Real-world scenarios","Imaginary scenarios","Nothing","Random guesses"],
"answer": "Real-world scenarios"
},
]

advanced_questions = [
{
"question": "At an advanced level, {skill} mainly focuses on?",
"options": ["Optimization and scalability","Basic definitions","Random facts","Nothing"],
"answer": "Optimization and scalability"
},
{
"question": "Advanced use of {skill} typically involves?",
"options": ["Complex problem solving","Avoiding challenges","Basic tasks only","None"],
"answer": "Complex problem solving"
},
{
"question": "{skill} performance issues are mainly caused by?",
"options": ["Poor implementation choices","Random luck","Weather conditions","None of these"],
"answer": "Poor implementation choices"
},
{
"question": "Expert-level {skill} usage is judged by?",
"options": ["Quality and efficiency of solutions","Random guessing","Avoiding work","None"],
"answer": "Quality and efficiency of solutions"
},
{
"question": "Advanced learners use {skill} to build?",
"options": ["Scalable systems","Basic prototypes only","Nothing","Random demos"],
"answer": "Scalable systems"
},
{
"question": "{skill} architecture decisions mainly impact?",
"options": ["System performance and reliability","Random outcomes","Nothing important","Unrelated factors"],
"answer": "System performance and reliability"
},
{
"question": "Which factor matters most when scaling {skill} in production?",
"options": ["Performance and reliability","Random guesses","Avoiding testing","None"],
"answer": "Performance and reliability"
},
{
"question": "{skill} expertise is highly valued in which kind of role?",
"options": ["Senior technical roles","Entry-level roles only","No role","Random role"],
"answer": "Senior technical roles"
},
{
"question": "Advanced {skill} problem solving mainly requires?",
"options": ["Deep conceptual understanding","Guesswork","Avoiding fundamentals","None"],
"answer": "Deep conceptual understanding"
},
{
"question": "{skill} integration challenges mostly arise from?",
"options": ["Compatibility and complexity issues","Random luck","Weather","None of these"],
"answer": "Compatibility and complexity issues"
},
{
"question": "Which best practice is critical for advanced {skill} usage?",
"options": ["Following industry standards","Ignoring guidelines","Avoiding documentation","None"],
"answer": "Following industry standards"
},
{
"question": "{skill} mastery is typically demonstrated through?",
"options": ["Real-world complex projects","Basic exercises only","Verbal claims","None"],
"answer": "Real-world complex projects"
},
{
"question": "At advanced levels, {skill} is mainly optimized for?",
"options": ["Speed and scalability","Random outcomes","Nothing","Basic functioning only"],
"answer": "Speed and scalability"
},
{
"question": "Which concept builds upon strong {skill} fundamentals?",
"options": ["Advanced specialization topics","Unrelated hobbies","Nothing","Random subjects"],
"answer": "Advanced specialization topics"
},
{
"question": "Advanced {skill} practitioners mainly focus on?",
"options": ["Best practices and efficiency","Avoiding standards","Random shortcuts","None"],
"answer": "Best practices and efficiency"
},
{
"question": "{skill} expert-level decisions are usually guided by?",
"options": ["Experience and data","Guesswork","Random luck","None"],
"answer": "Experience and data"
},
{
"question": "Which is a sign of advanced proficiency in {skill}?",
"options": ["Solving complex real-world problems","Avoiding difficult tasks","Basic knowledge only","None"],
"answer": "Solving complex real-world problems"
},
{
"question": "{skill} at scale requires careful attention to?",
"options": ["Performance, security and reliability","Random guesses","Nothing","Avoiding testing"],
"answer": "Performance, security and reliability"
},
{
"question": "Advanced {skill} roles often require?",
"options": ["Strong problem-solving and design skills","No skills at all","Random talent","None"],
"answer": "Strong problem-solving and design skills"
},
{
"question": "{skill} excellence is usually reflected in?",
"options": ["Robust, efficient, well-designed solutions","Random outputs","Basic answers only","None"],
"answer": "Robust, efficient, well-designed solutions"
},
]

# ------------------ SKILL-SPECIFIC QUESTION BANKS ------------------
# For the top 6 skills, real questions replace the generic templates.
# Format identical to beginner/intermediate/advanced_questions above.
# generate_quiz_for_skill() in app.py uses these when the skill matches.

skill_specific_questions = {
    "Python": {
        "Beginner": [
            {"question": "What keyword is used to define a function in Python?", "options": ["def", "func", "fn", "define"], "answer": "def"},
            {"question": "Which of the following is a valid Python comment?", "options": ["# this is a comment", "// this is a comment", "/* comment */", "<!-- comment -->"], "answer": "# this is a comment"},
            {"question": "What does 'print()' do in Python?", "options": ["Outputs text to the console", "Saves a file", "Creates a variable", "Imports a module"], "answer": "Outputs text to the console"},
            {"question": "Which data type represents True or False in Python?", "options": ["bool", "int", "str", "float"], "answer": "bool"},
            {"question": "How do you create a list in Python?", "options": ["my_list = [1, 2, 3]", "my_list = (1, 2, 3)", "my_list = {1, 2, 3}", "my_list = <1, 2, 3>"], "answer": "my_list = [1, 2, 3]"},
            {"question": "What is the output of 'type(3.14)' in Python?", "options": ["<class 'float'>", "<class 'int'>", "<class 'str'>", "<class 'num'>"], "answer": "<class 'float'>"},
            {"question": "Which keyword is used to create a loop in Python?", "options": ["for", "loop", "each", "iterate"], "answer": "for"},
            {"question": "How do you import a module in Python?", "options": ["import module_name", "include module_name", "using module_name", "require module_name"], "answer": "import module_name"},
            {"question": "What does 'len()' return?", "options": ["Length of an object", "Type of an object", "Value of an object", "Index of an object"], "answer": "Length of an object"},
            {"question": "Which of these is a Python string?", "options": ["\"Hello\"", "42", "3.14", "True"], "answer": "\"Hello\""},
            {"question": "How do you check the Python version?", "options": ["python --version", "python -check", "version python", "python.version"], "answer": "python --version"},
            {"question": "What symbol is used for string formatting in Python f-strings?", "options": ["f", "$", "@", "%"], "answer": "f"},
            {"question": "How do you open a file in Python?", "options": ["open('file.txt')", "file.open('file.txt')", "read('file.txt')", "load('file.txt')"], "answer": "open('file.txt')"},
            {"question": "What is a Python tuple?", "options": ["An ordered, immutable sequence", "An ordered, mutable sequence", "An unordered collection", "A key-value mapping"], "answer": "An ordered, immutable sequence"},
            {"question": "Which of these creates a dictionary in Python?", "options": ["{\"key\": \"value\"}", "[\"key\", \"value\"]", "(\"key\", \"value\")", "\"key\" : \"value\""], "answer": "{\"key\": \"value\"}"},
            {"question": "What does the 'input()' function do in Python?", "options": ["Reads a line of text from the user", "Writes to a file", "Imports a library", "Defines a constant"], "answer": "Reads a line of text from the user"},
            {"question": "Which operator is used for exponentiation in Python?", "options": ["**", "^", "exp()", "pow"], "answer": "**"},
            {"question": "What does 'range(5)' generate?", "options": ["Numbers from 0 to 4", "Numbers from 1 to 5", "Numbers from 0 to 5", "Just the number 5"], "answer": "Numbers from 0 to 4"},
            {"question": "Which keyword is used to exit a loop early in Python?", "options": ["break", "stop", "exit", "end"], "answer": "break"},
            {"question": "What is the correct way to write an if-else statement in Python?", "options": ["if x: ... else: ...", "if (x) {...} else {...}", "if x then ... else ...", "switch(x) {...}"], "answer": "if x: ... else: ..."},
            {"question": "How do you add a comment that spans multiple lines in Python?", "options": ["Triple-quoted string", "// at start of each line", "<!-- comment -->", "/* comment */"], "answer": "Triple-quoted string"},
            {"question": "What is the result of '5 // 2' in Python?", "options": ["2", "2.5", "3", "1"], "answer": "2"},
            {"question": "Which method converts a string to all lowercase?", "options": [".lower()", ".small()", ".down()", ".minimize()"], "answer": ".lower()"},
            {"question": "What does 'append()' do to a Python list?", "options": ["Adds an item to the end of the list", "Removes the last item", "Sorts the list", "Reverses the list"], "answer": "Adds an item to the end of the list"},
            {"question": "How do you create an empty dictionary in Python?", "options": ["{}", "[]", "()", "dict[]"], "answer": "{}"},
        ],
        "Intermediate": [
            {"question": "What does the 'with' statement do in Python?", "options": ["Manages context and resources automatically", "Creates a loop", "Defines a function", "Imports a module"], "answer": "Manages context and resources automatically"},
            {"question": "What is a list comprehension in Python?", "options": ["A concise way to create lists from iterables", "A way to sort a list", "A method to delete list items", "A function that converts tuples to lists"], "answer": "A concise way to create lists from iterables"},
            {"question": "What does *args do in a Python function?", "options": ["Allows passing a variable number of positional arguments", "Unpacks a dictionary", "Creates keyword arguments", "Multiplies arguments"], "answer": "Allows passing a variable number of positional arguments"},
            {"question": "What is a Python decorator?", "options": ["A function that wraps another function to extend its behavior", "A method to decorate strings", "A way to add comments", "A type of class"], "answer": "A function that wraps another function to extend its behavior"},
            {"question": "What does 'enumerate()' do?", "options": ["Returns (index, value) pairs from an iterable", "Sorts an iterable", "Filters an iterable", "Maps a function over an iterable"], "answer": "Returns (index, value) pairs from an iterable"},
            {"question": "What is the difference between '==' and 'is' in Python?", "options": ["'==' checks value equality; 'is' checks identity", "They are identical", "'is' checks value; '==' checks type", "'is' is for strings only"], "answer": "'==' checks value equality; 'is' checks identity"},
            {"question": "What is a Python generator?", "options": ["A function that yields values lazily one at a time", "A function that returns all values at once", "A class for creating objects", "A module for generating random data"], "answer": "A function that yields values lazily one at a time"},
            {"question": "How do you handle exceptions in Python?", "options": ["try / except blocks", "if / else blocks", "catch / throw blocks", "error / resolve blocks"], "answer": "try / except blocks"},
            {"question": "What does the 'map()' function do?", "options": ["Applies a function to every item in an iterable", "Creates a dictionary", "Searches for an item", "Merges two iterables"], "answer": "Applies a function to every item in an iterable"},
            {"question": "What is the purpose of '__init__' in a Python class?", "options": ["Initializes a new object instance", "Destroys an object", "Imports a module", "Defines a static method"], "answer": "Initializes a new object instance"},
            {"question": "What does the 'zip()' function do in Python?", "options": ["Combines multiple iterables element-wise into tuples", "Compresses a file", "Sorts two lists together", "Merges two dictionaries"], "answer": "Combines multiple iterables element-wise into tuples"},
            {"question": "What is the purpose of 'self' in a Python class method?", "options": ["Refers to the current instance of the class", "Refers to the parent class", "A reserved keyword for static methods", "Refers to the module itself"], "answer": "Refers to the current instance of the class"},
            {"question": "What does a Python set comprehension look like?", "options": ["{x for x in iterable}", "[x for x in iterable]", "(x for x in iterable)", "<x for x in iterable>"], "answer": "{x for x in iterable}"},
            {"question": "What is the difference between a shallow copy and a deep copy?", "options": ["A shallow copy copies references to nested objects; a deep copy copies nested objects fully", "They are identical operations", "Deep copy only works on strings", "Shallow copy duplicates the entire object recursively"], "answer": "A shallow copy copies references to nested objects; a deep copy copies nested objects fully"},
            {"question": "What does the 'lambda' keyword create in Python?", "options": ["An anonymous, inline function", "A named class", "A loop construct", "A module alias"], "answer": "An anonymous, inline function"},
            {"question": "What is the purpose of '__name__ == \"__main__\"' in a Python script?", "options": ["Checks if the script is run directly rather than imported", "Defines the entry class", "Names the current module", "Validates the script's syntax"], "answer": "Checks if the script is run directly rather than imported"},
            {"question": "What does 'super()' do in a Python subclass?", "options": ["Provides access to methods of the parent class", "Creates a new subclass", "Deletes the parent class", "Defines a static method"], "answer": "Provides access to methods of the parent class"},
            {"question": "What is the difference between a list and a tuple in Python?", "options": ["Lists are mutable; tuples are immutable", "Tuples are mutable; lists are immutable", "They are functionally identical", "Lists can't hold mixed types"], "answer": "Lists are mutable; tuples are immutable"},
            {"question": "What does 'isinstance()' check in Python?", "options": ["Whether an object is an instance of a given class or type", "Whether two objects are equal", "Whether a variable is defined", "Whether a function has been called"], "answer": "Whether an object is an instance of a given class or type"},
            {"question": "What is a virtual environment used for in Python?", "options": ["Isolating project dependencies from the global Python installation", "Running Python code in a browser", "Speeding up script execution", "Compiling Python to machine code"], "answer": "Isolating project dependencies from the global Python installation"},
        ],
        "Advanced": [
            {"question": "What is the Global Interpreter Lock (GIL) in Python?", "options": ["A mutex that prevents multiple threads from executing Python bytecode simultaneously", "A security feature for global variables", "A memory allocation mechanism", "A garbage collector"], "answer": "A mutex that prevents multiple threads from executing Python bytecode simultaneously"},
            {"question": "What does 'asyncio' enable in Python?", "options": ["Asynchronous I/O with coroutines", "Multi-threading", "Parallel CPU computation", "Type checking"], "answer": "Asynchronous I/O with coroutines"},
            {"question": "What is a metaclass in Python?", "options": ["A class that defines how other classes are created", "A parent class", "An abstract class", "A singleton class"], "answer": "A class that defines how other classes are created"},
            {"question": "What does '__slots__' do in a Python class?", "options": ["Restricts instance attributes and reduces memory usage", "Defines class methods", "Enables multiple inheritance", "Creates static variables"], "answer": "Restricts instance attributes and reduces memory usage"},
            {"question": "What is the purpose of 'functools.lru_cache'?", "options": ["Memoizes function results to speed up repeated calls", "Creates lazy functions", "Locks function execution", "Handles function errors"], "answer": "Memoizes function results to speed up repeated calls"},
            {"question": "What is a Python descriptor?", "options": ["An object that defines __get__, __set__, or __delete__ to control attribute access", "A documentation string", "A property alias", "A type annotation"], "answer": "An object that defines __get__, __set__, or __delete__ to control attribute access"},
            {"question": "What is the time complexity of lookups in a Python dict?", "options": ["O(1) average case", "O(n)", "O(log n)", "O(n\u00b2)"], "answer": "O(1) average case"},
            {"question": "What does 'weakref' do in Python?", "options": ["Creates references that don't prevent garbage collection", "Creates strong references", "Weakens a class hierarchy", "Limits module imports"], "answer": "Creates references that don't prevent garbage collection"},
            {"question": "What is monkey-patching in Python?", "options": ["Dynamically modifying a class or module at runtime", "A testing technique for mocking objects", "A way to patch security vulnerabilities", "A code review process"], "answer": "Dynamically modifying a class or module at runtime"},
            {"question": "What does 'contextlib.contextmanager' do?", "options": ["Turns a generator function into a context manager", "Creates a thread context", "Manages class contexts", "Creates asynchronous contexts"], "answer": "Turns a generator function into a context manager"},
            {"question": "What does the '@staticmethod' decorator do in a Python class?", "options": ["Defines a method that doesn't access instance or class state", "Defines a method that can only be called on instances", "Forces a method to run asynchronously", "Caches the method's return value"], "answer": "Defines a method that doesn't access instance or class state"},
            {"question": "What is method resolution order (MRO) in Python?", "options": ["The order in which base classes are searched when looking up a method", "The order methods are defined in a file", "The order decorators are applied", "The execution order of class instances"], "answer": "The order in which base classes are searched when looking up a method"},
            {"question": "What does 'yield from' do in a Python generator?", "options": ["Delegates iteration to a sub-generator or iterable", "Returns a value immediately and stops the generator", "Imports another generator module", "Raises an exception inside the generator"], "answer": "Delegates iteration to a sub-generator or iterable"},
            {"question": "What is the purpose of Python's 'abc' module?", "options": ["Defining abstract base classes that enforce method implementation", "Sorting alphabetic strings", "Encoding data as base64", "Managing asynchronous coroutines"], "answer": "Defining abstract base classes that enforce method implementation"},
            {"question": "What does 'multiprocessing' provide that 'threading' doesn't, due to the GIL?", "options": ["True parallel execution across CPU cores", "Faster I/O operations", "Lower memory usage", "Built-in async support"], "answer": "True parallel execution across CPU cores"},
            {"question": "What is duck typing in Python?", "options": ["An object's suitability is determined by the presence of methods/attributes, not its type", "A strict type-checking system", "A way to convert types automatically", "A pattern for class inheritance only"], "answer": "An object's suitability is determined by the presence of methods/attributes, not its type"},
            {"question": "What does '__call__' allow a Python object to do?", "options": ["Be invoked like a function using parentheses", "Be compared with other objects", "Be iterated over with a for loop", "Be converted to a string"], "answer": "Be invoked like a function using parentheses"},
            {"question": "What is the purpose of 'dataclasses' in Python?", "options": ["Automatically generating boilerplate like __init__ and __repr__ for classes storing data", "Converting classes to dictionaries", "Validating database schemas", "Serializing classes to JSON automatically"], "answer": "Automatically generating boilerplate like __init__ and __repr__ for classes storing data"},
            {"question": "What does 'pickle' do in Python?", "options": ["Serializes and deserializes Python objects to/from a byte stream", "Compresses text files", "Encrypts sensitive data", "Formats code automatically"], "answer": "Serializes and deserializes Python objects to/from a byte stream"},
            {"question": "What is a coroutine in Python's asyncio model?", "options": ["A function defined with 'async def' that can be paused and resumed", "A thread that runs in the background", "A process spawned by multiprocessing", "A synchronous generator"], "answer": "A function defined with 'async def' that can be paused and resumed"},
        ],
    },

    "JavaScript": {
        "Beginner": [
            {"question": "Which keyword declares a variable in modern JavaScript?", "options": ["let", "var", "dim", "int"], "answer": "let"},
            {"question": "What does 'console.log()' do?", "options": ["Prints output to the browser console", "Saves a file", "Creates an alert", "Defines a function"], "answer": "Prints output to the browser console"},
            {"question": "How do you write a comment in JavaScript?", "options": ["// This is a comment", "# This is a comment", "<!-- comment -->", "/* only */ this way"], "answer": "// This is a comment"},
            {"question": "What does 'typeof' return for the value 42?", "options": ["\"number\"", "\"integer\"", "\"int\"", "\"42\""], "answer": "\"number\""},
            {"question": "How do you create a function in JavaScript?", "options": ["function myFunc() {}", "def myFunc():", "fn myFunc() {}", "func myFunc() {}"], "answer": "function myFunc() {}"},
            {"question": "What is the correct way to write an array in JavaScript?", "options": ["let arr = [1, 2, 3]", "let arr = (1, 2, 3)", "let arr = {1, 2, 3}", "let arr = <1, 2, 3>"], "answer": "let arr = [1, 2, 3]"},
            {"question": "Which operator is used for strict equality in JavaScript?", "options": ["===", "==", "=", "!="], "answer": "==="},
            {"question": "What does 'undefined' mean in JavaScript?", "options": ["A variable that has been declared but not assigned a value", "A variable that doesn't exist", "A null object", "An error type"], "answer": "A variable that has been declared but not assigned a value"},
            {"question": "How do you add an element to the end of a JavaScript array?", "options": ["arr.push(item)", "arr.add(item)", "arr.append(item)", "arr.insert(item)"], "answer": "arr.push(item)"},
            {"question": "What HTML tag links a JavaScript file?", "options": ["<script src='file.js'>", "<js src='file.js'>", "<link href='file.js'>", "<javascript src='file.js'>"], "answer": "<script src='file.js'>"},
            {"question": "How do you write an if statement in JavaScript?", "options": ["if (condition) { ... }", "if condition: ...", "if condition then ...", "when (condition) { ... }"], "answer": "if (condition) { ... }"},
            {"question": "Which method converts a string to a number in JavaScript?", "options": ["Number()", "toInt()", "parseStr()", "convert()"], "answer": "Number()"},
            {"question": "What does 'JSON.parse()' do?", "options": ["Converts a JSON string into a JavaScript object", "Converts an object into a JSON string", "Validates JSON syntax only", "Deletes JSON keys"], "answer": "Converts a JSON string into a JavaScript object"},
            {"question": "How do you write a for loop in JavaScript?", "options": ["for (let i = 0; i < n; i++) { ... }", "for i in range(n): ...", "for (i = 0 to n) { ... }", "loop (i, n) { ... }"], "answer": "for (let i = 0; i < n; i++) { ... }"},
            {"question": "What does 'const' do when declaring a variable?", "options": ["Creates a variable that cannot be reassigned", "Creates a global variable", "Creates a variable visible only in loops", "Creates a function"], "answer": "Creates a variable that cannot be reassigned"},
            {"question": "Which method removes the last item from a JavaScript array?", "options": ["arr.pop()", "arr.remove()", "arr.delete()", "arr.shift()"], "answer": "arr.pop()"},
            {"question": "What is the correct way to write a string in JavaScript?", "options": ["'Hello' or \"Hello\"", "Hello", "<Hello>", "(Hello)"], "answer": "'Hello' or \"Hello\""},
            {"question": "What does the '+' operator do when used between two strings?", "options": ["Concatenates them", "Subtracts them", "Multiplies their lengths", "Throws an error"], "answer": "Concatenates them"},
            {"question": "How do you select an HTML element by id in JavaScript?", "options": ["document.getElementById('id')", "document.selectId('id')", "document.find('id')", "document.id('id')"], "answer": "document.getElementById('id')"},
            {"question": "What does 'NaN' stand for in JavaScript?", "options": ["Not a Number", "Null and Null", "New Array Node", "No Assigned Number"], "answer": "Not a Number"},
        ],
        "Intermediate": [
            {"question": "What is a Promise in JavaScript?", "options": ["An object representing the eventual completion or failure of an async operation", "A function guarantee", "A strict variable declaration", "An error handler"], "answer": "An object representing the eventual completion or failure of an async operation"},
            {"question": "What does 'async/await' do in JavaScript?", "options": ["Allows writing asynchronous code in a synchronous style", "Creates parallel threads", "Blocks code execution", "Speeds up loops"], "answer": "Allows writing asynchronous code in a synchronous style"},
            {"question": "What is the difference between 'null' and 'undefined' in JS?", "options": ["null is assigned intentionally; undefined means not yet assigned", "They are identical", "null means not declared; undefined means empty", "undefined is for objects; null for primitives"], "answer": "null is assigned intentionally; undefined means not yet assigned"},
            {"question": "What is event bubbling in JavaScript?", "options": ["Events propagate from child to parent elements", "Events fire multiple times", "Events only fire on the root element", "Events propagate from parent to child"], "answer": "Events propagate from child to parent elements"},
            {"question": "What is the purpose of 'Array.prototype.reduce()'?", "options": ["Reduces array to a single value by applying a function cumulatively", "Filters array elements", "Maps elements to new values", "Sorts the array"], "answer": "Reduces array to a single value by applying a function cumulatively"},
            {"question": "What is closure in JavaScript?", "options": ["A function that retains access to its outer scope even after the outer function has returned", "A way to close a browser window", "A method to end a loop", "A sealed object"], "answer": "A function that retains access to its outer scope even after the outer function has returned"},
            {"question": "What does 'this' refer to in an arrow function?", "options": ["The enclosing lexical context (not the function itself)", "The function itself", "The global object always", "The calling object"], "answer": "The enclosing lexical context (not the function itself)"},
            {"question": "What is destructuring in JavaScript?", "options": ["Unpacking values from arrays or properties from objects into distinct variables", "Removing elements from an array", "Breaking down a string", "Deleting object properties"], "answer": "Unpacking values from arrays or properties from objects into distinct variables"},
            {"question": "What is the Prototype chain in JavaScript?", "options": ["A mechanism by which objects inherit properties from other objects", "A linked list data structure", "A way to chain promises", "A CSS selector pattern"], "answer": "A mechanism by which objects inherit properties from other objects"},
            {"question": "What does 'localStorage.setItem()' do?", "options": ["Stores a key-value pair in the browser's local storage", "Saves to a server", "Creates a cookie", "Writes to a file"], "answer": "Stores a key-value pair in the browser's local storage"},
            {"question": "What does the spread operator '...' do in JavaScript?", "options": ["Expands an iterable into individual elements", "Combines two functions", "Declares a variable", "Negates a boolean"], "answer": "Expands an iterable into individual elements"},
            {"question": "What is the purpose of 'Array.prototype.filter()'?", "options": ["Creates a new array with elements that pass a test", "Sorts an array in place", "Converts an array to a string", "Removes duplicates automatically"], "answer": "Creates a new array with elements that pass a test"},
            {"question": "What does 'JSON.stringify()' do?", "options": ["Converts a JavaScript object into a JSON string", "Parses a JSON string into an object", "Validates an object's structure", "Deep clones an object"], "answer": "Converts a JavaScript object into a JSON string"},
            {"question": "What is hoisting in JavaScript?", "options": ["Variable and function declarations are moved to the top of their scope before execution", "A way to optimize loops", "A method for sorting arrays", "A CSS positioning technique"], "answer": "Variable and function declarations are moved to the top of their scope before execution"},
            {"question": "What does 'Array.prototype.find()' return?", "options": ["The first element that satisfies a test, or undefined", "A boolean indicating presence", "The index of the matched element", "A new filtered array"], "answer": "The first element that satisfies a test, or undefined"},
            {"question": "What is the purpose of template literals in JavaScript?", "options": ["Allow embedded expressions and multi-line strings using backticks", "Define class templates", "Create reusable HTML templates only", "Replace JSON formatting"], "answer": "Allow embedded expressions and multi-line strings using backticks"},
            {"question": "What does 'Object.keys()' return?", "options": ["An array of an object's own enumerable property names", "An array of an object's values", "A boolean checking if keys exist", "The object's prototype"], "answer": "An array of an object's own enumerable property names"},
            {"question": "What is the difference between 'let' and 'var' in JavaScript?", "options": ["'let' is block-scoped; 'var' is function-scoped", "They behave identically", "'var' cannot be reassigned", "'let' is hoisted with an initial value"], "answer": "'let' is block-scoped; 'var' is function-scoped"},
            {"question": "What does 'Array.prototype.some()' check?", "options": ["Whether at least one element passes a given test", "Whether all elements pass a test", "The total count of elements", "Whether the array is empty"], "answer": "Whether at least one element passes a given test"},
            {"question": "What is the purpose of the 'fetch()' API in JavaScript?", "options": ["Making asynchronous HTTP requests", "Reading local files", "Querying a local database", "Compiling JavaScript code"], "answer": "Making asynchronous HTTP requests"},
        ],
        "Advanced": [
            {"question": "What is the event loop in JavaScript?", "options": ["A mechanism that handles asynchronous callbacks by monitoring the call stack and task queue", "A for loop variant", "A browser rendering cycle", "A promise chain"], "answer": "A mechanism that handles asynchronous callbacks by monitoring the call stack and task queue"},
            {"question": "What is a WeakMap in JavaScript?", "options": ["A Map where keys are weakly referenced and can be garbage collected", "A smaller version of Map", "A read-only Map", "A Map with weak validation"], "answer": "A Map where keys are weakly referenced and can be garbage collected"},
            {"question": "What is tail-call optimization?", "options": ["An optimization where recursive calls in tail position don't add new stack frames", "Optimizing the last item in an array", "A way to end function calls faster", "Caching function results"], "answer": "An optimization where recursive calls in tail position don't add new stack frames"},
            {"question": "What does 'Proxy' do in JavaScript?", "options": ["Intercepts and customizes operations performed on an object", "Creates a server proxy", "Caches API responses", "Manages promises"], "answer": "Intercepts and customizes operations performed on an object"},
            {"question": "What is the difference between microtasks and macrotasks?", "options": ["Microtasks (Promises) run before macrotasks (setTimeout) in the event loop", "Macrotasks run first always", "They are the same", "Microtasks are synchronous; macrotasks are async"], "answer": "Microtasks (Promises) run before macrotasks (setTimeout) in the event loop"},
            {"question": "What is tree shaking in JavaScript bundlers?", "options": ["Removing unused code from the bundle during build time", "A DOM manipulation technique", "Garbage collecting old DOM nodes", "Organizing modules in a tree structure"], "answer": "Removing unused code from the bundle during build time"},
            {"question": "What does 'Symbol' provide in JavaScript?", "options": ["A unique, immutable primitive value often used as object keys", "A mathematical symbol type", "A string alias", "A class decorator"], "answer": "A unique, immutable primitive value often used as object keys"},
            {"question": "What is a Service Worker?", "options": ["A script running in the background to enable offline functionality and push notifications", "A background thread", "A server-side script", "A web component"], "answer": "A script running in the background to enable offline functionality and push notifications"},
            {"question": "What is memoization in JavaScript?", "options": ["Caching function return values to avoid redundant computations", "Storing variables in memory", "Memorizing code", "A design pattern for singletons"], "answer": "Caching function return values to avoid redundant computations"},
            {"question": "What does 'Object.freeze()' do?", "options": ["Prevents any changes to an object's properties", "Creates a deep copy of an object", "Seals an object allowing value changes but not new props", "Locks a variable"], "answer": "Prevents any changes to an object's properties"},
            {"question": "What is currying in JavaScript?", "options": ["Transforming a function with multiple arguments into a sequence of functions each taking one argument", "A method for sorting nested arrays", "A way to cache function calls", "A technique for chaining promises"], "answer": "Transforming a function with multiple arguments into a sequence of functions each taking one argument"},
            {"question": "What does 'Object.defineProperty()' allow you to do?", "options": ["Precisely control a property's behavior such as writability and enumerability", "Delete a property from an object", "Clone an object deeply", "Bind a function's 'this' context"], "answer": "Precisely control a property's behavior such as writability and enumerability"},
            {"question": "What is the purpose of generator functions ('function*') in JavaScript?", "options": ["Produce a sequence of values lazily using 'yield', pausing and resuming execution", "Define static class methods", "Generate random numbers", "Create immutable objects"], "answer": "Produce a sequence of values lazily using 'yield', pausing and resuming execution"},
            {"question": "What is the difference between 'call', 'apply', and 'bind' in JavaScript?", "options": ["All set 'this'; 'call' takes args individually, 'apply' takes an array, 'bind' returns a new bound function", "They are interchangeable in every case", "'bind' invokes the function immediately", "'apply' only works on arrow functions"], "answer": "All set 'this'; 'call' takes args individually, 'apply' takes an array, 'bind' returns a new bound function"},
            {"question": "What is a Proxy trap in JavaScript?", "options": ["A handler function that intercepts a specific operation like get or set on a Proxy", "An error thrown by invalid code", "A breakpoint in dev tools", "A type of closure"], "answer": "A handler function that intercepts a specific operation like get or set on a Proxy"},
            {"question": "What does 'Object.freeze()' fail to prevent in nested objects?", "options": ["Mutation of nested object properties (freeze is shallow)", "Reassignment of the top-level variable", "Adding new top-level properties", "Deleting top-level properties"], "answer": "Mutation of nested object properties (freeze is shallow)"},
            {"question": "What is the purpose of 'Array.prototype.flatMap()'?", "options": ["Maps each element and flattens the result by one level", "Sorts and flattens nested arrays", "Removes falsy values from an array", "Converts an array to a Set"], "answer": "Maps each element and flattens the result by one level"},
            {"question": "What does the 'in' operator check in JavaScript?", "options": ["Whether a property exists in an object (including inherited ones)", "Whether a value exists in an array only", "Whether two objects are equal", "Whether a variable is of a given type"], "answer": "Whether a property exists in an object (including inherited ones)"},
            {"question": "What is module-level 'tree shaking' dependent on in JavaScript bundlers?", "options": ["Static analysis of ES module import/export statements", "Dynamic require() calls", "CommonJS module wrapping", "Runtime reflection"], "answer": "Static analysis of ES module import/export statements"},
            {"question": "What does 'structuredClone()' provide in modern JavaScript?", "options": ["A built-in deep clone of objects, including circular references", "A shallow copy utility", "A way to clone DOM nodes only", "A method to clone functions"], "answer": "A built-in deep clone of objects, including circular references"},
        ],
    },

    "SQL": {
        "Beginner": [
            {"question": "What does SQL stand for?", "options": ["Structured Query Language", "Standard Query Logic", "Simple Question Language", "Sequential Query Layer"], "answer": "Structured Query Language"},
            {"question": "Which SQL command retrieves data from a table?", "options": ["SELECT", "GET", "FETCH", "READ"], "answer": "SELECT"},
            {"question": "Which clause filters rows in a SELECT query?", "options": ["WHERE", "FILTER", "HAVING", "LIMIT"], "answer": "WHERE"},
            {"question": "How do you retrieve all columns from a table called 'users'?", "options": ["SELECT * FROM users", "GET ALL users", "FETCH users.*", "SELECT users"], "answer": "SELECT * FROM users"},
            {"question": "Which SQL command adds a new row to a table?", "options": ["INSERT INTO", "ADD ROW", "PUT INTO", "APPEND"], "answer": "INSERT INTO"},
            {"question": "What does 'ORDER BY' do in SQL?", "options": ["Sorts query results", "Filters results", "Groups results", "Joins tables"], "answer": "Sorts query results"},
            {"question": "What keyword removes duplicate rows from results?", "options": ["DISTINCT", "UNIQUE", "NODUPE", "DIFFERENT"], "answer": "DISTINCT"},
            {"question": "Which SQL clause limits the number of rows returned?", "options": ["LIMIT", "TOP", "MAX", "STOP"], "answer": "LIMIT"},
            {"question": "What does 'NULL' represent in SQL?", "options": ["An absent or unknown value", "Zero", "An empty string", "False"], "answer": "An absent or unknown value"},
            {"question": "Which command updates existing rows in a table?", "options": ["UPDATE", "MODIFY", "CHANGE", "ALTER ROW"], "answer": "UPDATE"},
            {"question": "Which SQL command deletes rows from a table?", "options": ["DELETE FROM", "REMOVE FROM", "DROP ROW", "CLEAR TABLE"], "answer": "DELETE FROM"},
            {"question": "Which SQL command creates a new table?", "options": ["CREATE TABLE", "NEW TABLE", "ADD TABLE", "MAKE TABLE"], "answer": "CREATE TABLE"},
            {"question": "What does the 'AS' keyword do in SQL?", "options": ["Creates an alias for a column or table", "Joins two tables", "Filters rows", "Sorts the result"], "answer": "Creates an alias for a column or table"},
            {"question": "Which operator checks for a range of values in SQL?", "options": ["BETWEEN", "RANGE", "WITHIN", "IN-BETWEEN"], "answer": "BETWEEN"},
            {"question": "What does the 'LIKE' operator do in SQL?", "options": ["Matches a pattern in a string column", "Compares two numbers", "Sorts text alphabetically", "Joins two tables"], "answer": "Matches a pattern in a string column"},
            {"question": "Which clause is used to combine results from multiple tables?", "options": ["JOIN", "MERGE", "LINK", "ATTACH"], "answer": "JOIN"},
            {"question": "What does 'IS NULL' check for in SQL?", "options": ["Whether a column's value is missing/unknown", "Whether a column's value is zero", "Whether a column's value is an empty string", "Whether a row exists"], "answer": "Whether a column's value is missing/unknown"},
            {"question": "Which SQL keyword renames a table or column temporarily in a query?", "options": ["AS", "RENAME", "ALIAS", "NAME"], "answer": "AS"},
            {"question": "What does 'ALTER TABLE' do in SQL?", "options": ["Modifies the structure of an existing table", "Deletes a table", "Renames a database", "Backs up table data"], "answer": "Modifies the structure of an existing table"},
            {"question": "What is a foreign key in SQL?", "options": ["A column that references the primary key of another table", "A key with no constraints", "An encrypted column", "The first column in a table"], "answer": "A column that references the primary key of another table"},
        ],
        "Intermediate": [
            {"question": "What is an INNER JOIN in SQL?", "options": ["Returns rows with matching values in both tables", "Returns all rows from both tables", "Returns only unmatched rows", "Combines tables without conditions"], "answer": "Returns rows with matching values in both tables"},
            {"question": "What does GROUP BY do in SQL?", "options": ["Groups rows sharing a value to allow aggregate functions", "Sorts results by groups", "Filters grouped rows", "Creates a new table"], "answer": "Groups rows sharing a value to allow aggregate functions"},
            {"question": "What is the HAVING clause used for?", "options": ["Filters groups after GROUP BY (cannot use WHERE for aggregates)", "Filters individual rows", "Joins two tables", "Orders grouped results"], "answer": "Filters groups after GROUP BY (cannot use WHERE for aggregates)"},
            {"question": "What does COUNT(*) return?", "options": ["The total number of rows, including NULLs", "Sum of a column", "The number of non-NULL values", "Maximum row count"], "answer": "The total number of rows, including NULLs"},
            {"question": "What is a LEFT JOIN?", "options": ["Returns all rows from the left table and matched rows from the right", "Returns only matching rows", "Returns all rows from both tables", "Returns rows only from the right table"], "answer": "Returns all rows from the left table and matched rows from the right"},
            {"question": "What is a subquery?", "options": ["A query nested inside another query", "A simplified version of a query", "A query stored in a view", "A query that runs in parallel"], "answer": "A query nested inside another query"},
            {"question": "What does the COALESCE function do?", "options": ["Returns the first non-NULL value in a list", "Combines two strings", "Groups NULL values", "Counts non-NULL values"], "answer": "Returns the first non-NULL value in a list"},
            {"question": "What is an index in SQL?", "options": ["A data structure that speeds up row lookups on a column", "A unique row identifier", "A sorted copy of a table", "A foreign key constraint"], "answer": "A data structure that speeds up row lookups on a column"},
            {"question": "What does UNION do in SQL?", "options": ["Combines results of two SELECT queries, removing duplicates", "Joins two tables on a key", "Creates a union of all indexes", "Merges columns from two tables"], "answer": "Combines results of two SELECT queries, removing duplicates"},
            {"question": "What is a PRIMARY KEY?", "options": ["A column (or set) that uniquely identifies each row in a table", "The first column of any table", "A mandatory index on every table", "The column with the highest values"], "answer": "A column (or set) that uniquely identifies each row in a table"},
            {"question": "What is a RIGHT JOIN in SQL?", "options": ["Returns all rows from the right table and matched rows from the left", "Returns only matching rows from both tables", "Returns all rows from the left table only", "Returns no rows by default"], "answer": "Returns all rows from the right table and matched rows from the left"},
            {"question": "What does the 'EXISTS' operator check in a subquery?", "options": ["Whether the subquery returns any rows", "Whether a column contains NULL", "Whether a table has any rows", "Whether an index exists"], "answer": "Whether the subquery returns any rows"},
            {"question": "What is the purpose of a VIEW in SQL?", "options": ["A virtual table based on the result of a stored query", "A physical copy of a table", "An index on multiple columns", "A backup mechanism"], "answer": "A virtual table based on the result of a stored query"},
            {"question": "What does a FULL OUTER JOIN return?", "options": ["All rows from both tables, with NULLs where there's no match", "Only matching rows from both tables", "Rows from the left table only", "Rows from the right table only"], "answer": "All rows from both tables, with NULLs where there's no match"},
            {"question": "What is the purpose of the 'CASE' statement in SQL?", "options": ["Adds conditional logic to a query, similar to if-else", "Defines a stored procedure", "Casts a column's data type", "Creates a case-insensitive index"], "answer": "Adds conditional logic to a query, similar to if-else"},
            {"question": "What does a self-join do in SQL?", "options": ["Joins a table to itself using aliases", "Joins a table to its index", "Automatically joins all related tables", "Joins a view to a table"], "answer": "Joins a table to itself using aliases"},
            {"question": "What is referential integrity in a relational database?", "options": ["Ensuring foreign key values always reference valid existing rows", "Ensuring no column allows NULL", "Ensuring all queries run fast", "Ensuring tables are normalized to 3NF"], "answer": "Ensuring foreign key values always reference valid existing rows"},
            {"question": "What does the 'ANY' or 'SOME' operator do in a SQL subquery comparison?", "options": ["Returns true if the comparison is true for at least one value returned by the subquery", "Returns true only if all values match", "Filters out NULL values", "Combines two subqueries"], "answer": "Returns true if the comparison is true for at least one value returned by the subquery"},
            {"question": "What is the purpose of a composite key?", "options": ["A primary key made up of two or more columns combined", "A key that auto-increments", "A key shared across multiple tables", "An encrypted key"], "answer": "A primary key made up of two or more columns combined"},
            {"question": "What does 'CAST()' do in SQL?", "options": ["Converts a value from one data type to another", "Casts a vote in a poll table", "Creates a temporary table", "Duplicates a row"], "answer": "Converts a value from one data type to another"},
        ],
        "Advanced": [
            {"question": "What is a CTE (Common Table Expression)?", "options": ["A temporary result set defined with WITH, referenced in the main query", "A compressed table expression", "A cross-table element", "A type of subquery that runs independently"], "answer": "A temporary result set defined with WITH, referenced in the main query"},
            {"question": "What is a window function in SQL?", "options": ["A function that performs calculations across a set of related rows without collapsing them", "A function applied to each row independently", "An aggregate that collapses all rows", "A function for rolling averages only"], "answer": "A function that performs calculations across a set of related rows without collapsing them"},
            {"question": "What does PARTITION BY do inside a window function?", "options": ["Divides the result set into partitions to apply the function independently", "Splits the table into physical partitions", "Creates indexed groups", "Filters rows before windowing"], "answer": "Divides the result set into partitions to apply the function independently"},
            {"question": "What is database normalization?", "options": ["Organizing data to reduce redundancy and improve integrity (1NF, 2NF, 3NF\u2026)", "Compressing database files", "Converting all columns to standard types", "Indexing all foreign keys"], "answer": "Organizing data to reduce redundancy and improve integrity (1NF, 2NF, 3NF\u2026)"},
            {"question": "What is ACID in database transactions?", "options": ["Atomicity, Consistency, Isolation, Durability", "Async, Concurrent, Indexed, Distributed", "Atomic, Cached, Integrated, Durable", "Atomic, Consistent, Immutable, Dynamic"], "answer": "Atomicity, Consistency, Isolation, Durability"},
            {"question": "What is a deadlock in SQL?", "options": ["When two transactions each hold a lock the other needs, causing indefinite blocking", "When a query takes too long", "When an index is corrupted", "When two queries return conflicting results"], "answer": "When two transactions each hold a lock the other needs, causing indefinite blocking"},
            {"question": "What is the difference between TRUNCATE and DELETE?", "options": ["TRUNCATE removes all rows faster without logging individual rows; DELETE is logged and supports WHERE", "They are identical", "DELETE is faster than TRUNCATE", "TRUNCATE supports WHERE clause"], "answer": "TRUNCATE removes all rows faster without logging individual rows; DELETE is logged and supports WHERE"},
            {"question": "What is a covering index?", "options": ["An index that includes all columns needed by a query, avoiding a table lookup", "An index covering the whole table", "A composite index on all columns", "An index that prevents NULL values"], "answer": "An index that includes all columns needed by a query, avoiding a table lookup"},
            {"question": "What is query plan / EXPLAIN used for?", "options": ["Analyzing how the database engine executes a query to identify bottlenecks", "Running a query safely", "Documenting a stored procedure", "Checking syntax errors"], "answer": "Analyzing how the database engine executes a query to identify bottlenecks"},
            {"question": "What is a materialized view?", "options": ["A view whose result set is stored on disk and refreshed on a schedule", "A regular view with caching", "A view that stores aggregates only", "A view with an index"], "answer": "A view whose result set is stored on disk and refreshed on a schedule"},
            {"question": "What is a correlated subquery?", "options": ["A subquery that references columns from the outer query, evaluated once per outer row", "A subquery that runs independently of the outer query", "A subquery stored as a view", "A subquery used only in INSERT statements"], "answer": "A subquery that references columns from the outer query, evaluated once per outer row"},
            {"question": "What is the purpose of database sharding?", "options": ["Splitting a large database horizontally across multiple servers to scale", "Encrypting sensitive columns", "Creating backup copies of a table", "Indexing every column automatically"], "answer": "Splitting a large database horizontally across multiple servers to scale"},
            {"question": "What does 'isolation level' control in a database transaction?", "options": ["How much one transaction's changes are visible to concurrent transactions", "How fast a transaction commits", "Whether a transaction can be rolled back", "How many rows a transaction can affect"], "answer": "How much one transaction's changes are visible to concurrent transactions"},
            {"question": "What is a non-clustered index?", "options": ["An index stored separately from the table data, containing pointers to the actual rows", "An index that physically reorders table rows", "An index that can only be used on primary keys", "A temporary in-memory index"], "answer": "An index stored separately from the table data, containing pointers to the actual rows"},
            {"question": "What does 'phantom read' refer to in database transactions?", "options": ["A transaction sees new rows that match its query when re-run, inserted by another transaction", "Reading a row that doesn't exist", "A read that times out", "A read of corrupted data"], "answer": "A transaction sees new rows that match its query when re-run, inserted by another transaction"},
            {"question": "What is denormalization used for in database design?", "options": ["Intentionally introducing redundancy to improve read performance", "Removing all redundancy for consistency", "Encrypting normalized tables", "Splitting one table into many smaller ones"], "answer": "Intentionally introducing redundancy to improve read performance"},
            {"question": "What does 'RANK()' do differently from 'ROW_NUMBER()' in SQL window functions?", "options": ["RANK() assigns the same rank to tied rows, skipping subsequent numbers; ROW_NUMBER() never ties", "They behave identically", "ROW_NUMBER() can tie rows; RANK() cannot", "RANK() only works with GROUP BY"], "answer": "RANK() assigns the same rank to tied rows, skipping subsequent numbers; ROW_NUMBER() never ties"},
            {"question": "What is a recursive CTE used for?", "options": ["Querying hierarchical or tree-structured data by referencing itself", "Speeding up simple SELECT queries", "Creating a temporary index", "Replacing the need for joins entirely"], "answer": "Querying hierarchical or tree-structured data by referencing itself"},
            {"question": "What does optimistic locking rely on to prevent conflicting updates?", "options": ["Checking a version/timestamp column before committing a change", "Locking the entire table during a read", "Disabling concurrent transactions", "Encrypting the row before update"], "answer": "Checking a version/timestamp column before committing a change"},
            {"question": "What is the purpose of partitioning a large table?", "options": ["Dividing a table into smaller physical segments to improve query performance and manageability", "Encrypting different sections of a table", "Creating multiple primary keys", "Automatically normalizing the schema"], "answer": "Dividing a table into smaller physical segments to improve query performance and manageability"},
        ],
    },

    "React": {
        "Beginner": [
            {"question": "What is React?", "options": ["A JavaScript library for building user interfaces", "A CSS framework", "A backend framework", "A database tool"], "answer": "A JavaScript library for building user interfaces"},
            {"question": "What is JSX?", "options": ["A syntax extension that lets you write HTML-like code in JavaScript", "A JavaScript XML parser", "A React state manager", "A type of CSS"], "answer": "A syntax extension that lets you write HTML-like code in JavaScript"},
            {"question": "How do you create a functional component in React?", "options": ["function MyComponent() { return <div/>; }", "class MyComponent extends Component {}", "const MyComponent = Component()", "def MyComponent(): return <div/>"], "answer": "function MyComponent() { return <div/>; }"},
            {"question": "What is 'props' in React?", "options": ["Data passed from a parent component to a child component", "Component state", "A type of event handler", "A styling mechanism"], "answer": "Data passed from a parent component to a child component"},
            {"question": "How do you render a list of items in React?", "options": ["Using Array.map() with a unique 'key' prop", "Using a for loop directly in JSX", "Using React.list()", "Using a forEach in JSX"], "answer": "Using Array.map() with a unique 'key' prop"},
            {"question": "What does 'useState' do in React?", "options": ["Adds state to a functional component", "Creates global state", "Connects to a database", "Manages routing"], "answer": "Adds state to a functional component"},
            {"question": "What is the virtual DOM in React?", "options": ["A lightweight in-memory representation of the real DOM used to optimize updates", "A copy of the CSS styles", "A server-side rendered DOM", "A browser feature"], "answer": "A lightweight in-memory representation of the real DOM used to optimize updates"},
            {"question": "How do you handle a click event in React?", "options": ["<button onClick={handleClick}>Click</button>", "<button onclick='handleClick()'>Click</button>", "<button on-click={handleClick}>Click</button>", "<button click={handleClick}>Click</button>"], "answer": "<button onClick={handleClick}>Click</button>"},
            {"question": "What must every React component return?", "options": ["A single root JSX element (or null)", "An array of elements", "A string", "An HTML document"], "answer": "A single root JSX element (or null)"},
            {"question": "What command creates a new React app with Create React App?", "options": ["npx create-react-app my-app", "npm new react my-app", "react create my-app", "npx react-new my-app"], "answer": "npx create-react-app my-app"},
            {"question": "How do you pass data from a parent to a child component in React?", "options": ["Via props", "Via global variables", "Via the URL only", "Via cookies"], "answer": "Via props"},
            {"question": "What does 'ReactDOM.createRoot()' do?", "options": ["Creates a root to render a React component tree into a DOM node", "Creates a new React project", "Compiles JSX to HTML", "Defines a new component class"], "answer": "Creates a root to render a React component tree into a DOM node"},
            {"question": "What is a React component, fundamentally?", "options": ["A reusable piece of UI defined as a function or class returning JSX", "A CSS stylesheet", "A backend API route", "A database table"], "answer": "A reusable piece of UI defined as a function or class returning JSX"},
            {"question": "How do you apply inline styles in JSX?", "options": ["style={{ color: 'red' }}", "style=\"color: red;\"", "css={ color: red }", "class=\"color-red\""], "answer": "style={{ color: 'red' }}"},
            {"question": "What does 'children' refer to as a prop in React?", "options": ["The content nested between a component's opening and closing tags", "The component's child components only in class form", "A list of all sibling components", "The DOM node's CSS children"], "answer": "The content nested between a component's opening and closing tags"},
            {"question": "What file extension is commonly used for React components with JSX?", "options": [".jsx", ".rjs", ".reactjs", ".rx"], "answer": ".jsx"},
            {"question": "How do you conditionally render content in JSX?", "options": ["Using a ternary operator or '&&' inside curly braces", "Using an if-tag", "Using <if> elements", "Using CSS media queries"], "answer": "Using a ternary operator or '&&' inside curly braces"},
            {"question": "What is the purpose of 'npm start' in a typical React project?", "options": ["Starts the local development server", "Builds the production bundle", "Installs dependencies", "Runs the test suite"], "answer": "Starts the local development server"},
            {"question": "Which hook lets you add state to a function component?", "options": ["useState", "useEffect", "useContext", "useRef"], "answer": "useState"},
            {"question": "What does importing React look like in a typical component file?", "options": ["import React from 'react';", "include React from 'react';", "require React from 'react';", "using React from 'react';"], "answer": "import React from 'react';"},
        ],
        "Intermediate": [
            {"question": "What is the purpose of 'useEffect' in React?", "options": ["Runs side effects (data fetching, subscriptions) after render", "Updates component state", "Handles form events", "Memoizes a value"], "answer": "Runs side effects (data fetching, subscriptions) after render"},
            {"question": "What is the Context API used for?", "options": ["Sharing state across components without prop drilling", "Routing between pages", "Managing async operations", "Styling components globally"], "answer": "Sharing state across components without prop drilling"},
            {"question": "What does the 'key' prop do in a React list?", "options": ["Helps React identify which items changed, were added, or removed", "Styles each list item", "Provides an ID for CSS", "Sets the tab order"], "answer": "Helps React identify which items changed, were added, or removed"},
            {"question": "When does 'useEffect' with an empty dependency array run?", "options": ["Only once, after the first render", "On every render", "Only when props change", "Only when state changes"], "answer": "Only once, after the first render"},
            {"question": "What is a controlled component in React?", "options": ["A form element whose value is controlled by React state", "A component with no props", "A component that controls its children", "A higher-order component"], "answer": "A form element whose value is controlled by React state"},
            {"question": "What is 'useRef' used for?", "options": ["Accessing DOM elements directly and persisting values without re-render", "Creating state", "Managing side effects", "Memoizing functions"], "answer": "Accessing DOM elements directly and persisting values without re-render"},
            {"question": "What does 'useMemo' do?", "options": ["Memoizes an expensive computed value, recomputing only when dependencies change", "Memoizes a callback function", "Creates a memo component", "Caches API results"], "answer": "Memoizes an expensive computed value, recomputing only when dependencies change"},
            {"question": "What is prop drilling?", "options": ["Passing props through many nested components that don't need them", "A way to validate props", "Drilling into a component's internal state", "Passing functions as props"], "answer": "Passing props through many nested components that don't need them"},
            {"question": "What is a React Fragment?", "options": ["A wrapper that groups elements without adding extra DOM nodes", "A code snippet", "A reusable piece of CSS", "A type of context"], "answer": "A wrapper that groups elements without adding extra DOM nodes"},
            {"question": "What does 'React.StrictMode' do?", "options": ["Highlights potential problems in the app during development with extra checks", "Enables TypeScript", "Locks component state", "Disables warnings in production"], "answer": "Highlights potential problems in the app during development with extra checks"},
            {"question": "What is the purpose of 'useReducer' in React?", "options": ["Manages complex state logic using a reducer function, similar to Redux", "Replaces useEffect entirely", "Optimizes rendering automatically", "Fetches data from an API"], "answer": "Manages complex state logic using a reducer function, similar to Redux"},
            {"question": "What does lifting state up mean in React?", "options": ["Moving shared state to the closest common ancestor component", "Increasing a component's render priority", "Moving state into local storage", "Converting state to props permanently"], "answer": "Moving shared state to the closest common ancestor component"},
            {"question": "What is a custom hook in React?", "options": ["A reusable function starting with 'use' that encapsulates stateful logic", "A hook provided only by third-party libraries", "A class method that mimics a hook", "A way to style components"], "answer": "A reusable function starting with 'use' that encapsulates stateful logic"},
            {"question": "What does React Router primarily provide?", "options": ["Client-side routing and navigation between views without full page reloads", "Server-side rendering", "State management", "API request handling"], "answer": "Client-side routing and navigation between views without full page reloads"},
            {"question": "What is the difference between state and props in React?", "options": ["State is managed within a component and can change; props are passed in and read-only", "Props can change; state cannot", "They are functionally identical", "State is only for class components"], "answer": "State is managed within a component and can change; props are passed in and read-only"},
            {"question": "What does 'PropTypes' help with in a React component?", "options": ["Validating the types of props passed to a component during development", "Styling component props", "Encrypting prop values", "Converting props to state"], "answer": "Validating the types of props passed to a component during development"},
            {"question": "What is a portal in React used for?", "options": ["Rendering a child into a DOM node outside the parent component's hierarchy", "Connecting to an external API", "Switching between routes", "Creating a new root for the app"], "answer": "Rendering a child into a DOM node outside the parent component's hierarchy"},
            {"question": "What happens when you call a state setter function from 'useState'?", "options": ["It schedules a re-render with the updated state value", "It immediately mutates the variable in place", "It pauses the component until manually resumed", "It only updates the DOM, not the state"], "answer": "It schedules a re-render with the updated state value"},
            {"question": "What is the purpose of cleanup functions returned from 'useEffect'?", "options": ["Running cleanup logic (like removing listeners) before the effect re-runs or the component unmounts", "Re-running the effect immediately", "Skipping the next render", "Caching the effect's result"], "answer": "Running cleanup logic (like removing listeners) before the effect re-runs or the component unmounts"},
            {"question": "What does conditional rendering with short-circuit '&&' rely on?", "options": ["JavaScript only evaluating the right-hand expression if the left is truthy", "A special JSX-only operator", "React's internal diffing algorithm", "CSS visibility rules"], "answer": "JavaScript only evaluating the right-hand expression if the left is truthy"},
        ],
        "Advanced": [
            {"question": "What is React Reconciliation?", "options": ["The process React uses to diff the virtual DOM and apply minimal real DOM updates", "The way React handles routing", "How React manages global state", "The process of code splitting"], "answer": "The process React uses to diff the virtual DOM and apply minimal real DOM updates"},
            {"question": "What is a Higher-Order Component (HOC)?", "options": ["A function that takes a component and returns a new enhanced component", "A parent component", "A component with many props", "A class-based component"], "answer": "A function that takes a component and returns a new enhanced component"},
            {"question": "What does 'useCallback' prevent?", "options": ["Unnecessary recreation of functions on every render", "Memory leaks", "Unnecessary state updates", "Redundant API calls"], "answer": "Unnecessary recreation of functions on every render"},
            {"question": "What is React Suspense used for?", "options": ["Displaying a fallback UI while a component is loading (lazy loading)", "Pausing state updates", "Deferring prop changes", "Managing async state"], "answer": "Displaying a fallback UI while a component is loading (lazy loading)"},
            {"question": "What is the React Fiber architecture?", "options": ["A rewrite of React's core algorithm enabling incremental rendering and prioritization", "A new state management library", "A CSS-in-JS framework built into React", "A way to write React in TypeScript"], "answer": "A rewrite of React's core algorithm enabling incremental rendering and prioritization"},
            {"question": "What is code splitting in React?", "options": ["Splitting a bundle into smaller chunks loaded on demand using React.lazy and dynamic import", "Splitting a component into multiple files", "Separating CSS from JS", "Breaking a monorepo into packages"], "answer": "Splitting a bundle into smaller chunks loaded on demand using React.lazy and dynamic import"},
            {"question": "What is the purpose of Error Boundaries?", "options": ["Catch JavaScript errors in child components and display a fallback UI", "Validate prop types", "Handle async errors in useEffect", "Prevent re-renders on error"], "answer": "Catch JavaScript errors in child components and display a fallback UI"},
            {"question": "What does React.memo do?", "options": ["Prevents a functional component from re-rendering if props haven't changed", "Memoizes a value inside a component", "Creates a pure class component", "Caches a useEffect result"], "answer": "Prevents a functional component from re-rendering if props haven't changed"},
            {"question": "What is the purpose of 'flushSync' in React?", "options": ["Forces React to flush state updates synchronously, bypassing batching", "Syncs state with a server", "Flushes the entire component tree", "Clears the virtual DOM"], "answer": "Forces React to flush state updates synchronously, bypassing batching"},
            {"question": "What is React Server Components?", "options": ["Components that render on the server and send HTML to the client without client-side JS", "Components inside Next.js only", "Components that fetch data server-side using useEffect", "Server-rendered class components"], "answer": "Components that render on the server and send HTML to the client without client-side JS"},
            {"question": "What problem does the React Compiler (React Forget) aim to solve?", "options": ["Automatically memoizing components and values to reduce unnecessary re-renders", "Compiling JSX faster at build time", "Replacing Babel for transpilation", "Generating TypeScript types automatically"], "answer": "Automatically memoizing components and values to reduce unnecessary re-renders"},
            {"question": "What is the purpose of 'useImperativeHandle'?", "options": ["Customizes the instance value exposed when using ref with forwardRef", "Forces a component to re-render imperatively", "Replaces useEffect for imperative code", "Handles imperative form validation"], "answer": "Customizes the instance value exposed when using ref with forwardRef"},
            {"question": "What is the significance of keys in React's reconciliation when items in a list are reordered?", "options": ["Stable keys let React correctly match elements across renders instead of re-creating them", "Keys only affect CSS animations", "Keys are purely cosmetic and don't affect rendering", "Keys determine the HTTP request order"], "answer": "Stable keys let React correctly match elements across renders instead of re-creating them"},
            {"question": "What does concurrent rendering in React enable?", "options": ["Interrupting and prioritizing rendering work so the UI stays responsive", "Rendering multiple apps on one page simultaneously", "Running components on multiple threads", "Skipping the virtual DOM entirely"], "answer": "Interrupting and prioritizing rendering work so the UI stays responsive"},
            {"question": "What is the purpose of 'useTransition' in React?", "options": ["Marks state updates as non-urgent so the UI can stay responsive during them", "Animates CSS transitions between components", "Transitions between routes smoothly", "Delays component mounting"], "answer": "Marks state updates as non-urgent so the UI can stay responsive during them"},
            {"question": "What is the difference between controlled and uncontrolled components in forms?", "options": ["Controlled components have their value driven by React state; uncontrolled rely on the DOM directly via refs", "Uncontrolled components can't have validation", "Controlled components don't accept user input", "They behave identically in React"], "answer": "Controlled components have their value driven by React state; uncontrolled rely on the DOM directly via refs"},
            {"question": "What does hydration mean in the context of server-rendered React apps?", "options": ["Attaching event listeners and React's internal state to server-rendered static HTML on the client", "Loading images lazily", "Refreshing the page automatically", "Fetching data after first paint"], "answer": "Attaching event listeners and React's internal state to server-rendered static HTML on the client"},
            {"question": "What is the purpose of 'useSyncExternalStore'?", "options": ["Safely subscribing to external data stores outside React, especially with concurrent rendering", "Synchronizing two components' state", "Storing data in localStorage", "Replacing Redux entirely"], "answer": "Safely subscribing to external data stores outside React, especially with concurrent rendering"},
            {"question": "What does batching mean in React 18+?", "options": ["Multiple state updates within an event are grouped into a single re-render", "Rendering components in alphabetical batches", "Sending API requests in groups", "Loading components in chunks via lazy()"], "answer": "Multiple state updates within an event are grouped into a single re-render"},
            {"question": "What is the purpose of the 'key' prop becoming part of a component's identity across re-renders with different keys?", "options": ["Changing the key forces React to unmount and remount the component fresh", "Changing the key only affects styling", "Changing the key triggers a network request", "Changing the key has no rendering effect"], "answer": "Changing the key forces React to unmount and remount the component fresh"},
        ],
    },

    "Java": {
        "Beginner": [
            {"question": "Which keyword is used to define a class in Java?", "options": ["class", "Class", "struct", "object"], "answer": "class"},
            {"question": "What is the entry point method of a Java application?", "options": ["public static void main(String[] args)", "def main()", "void main()", "start()"], "answer": "public static void main(String[] args)"},
            {"question": "Which keyword creates an instance of a class in Java?", "options": ["new", "create", "instance", "make"], "answer": "new"},
            {"question": "What is the default value of a boolean variable in Java?", "options": ["false", "true", "0", "null"], "answer": "false"},
            {"question": "Which of these is a primitive data type in Java?", "options": ["int", "String", "ArrayList", "Object"], "answer": "int"},
            {"question": "How do you declare a constant in Java?", "options": ["final int X = 10;", "const int X = 10;", "static int X = 10;", "readonly int X = 10;"], "answer": "final int X = 10;"},
            {"question": "Which symbol is used for single-line comments in Java?", "options": ["//", "#", "<!--", "/* */ only"], "answer": "//"},
            {"question": "What does the 'extends' keyword do in Java?", "options": ["Inherits from a parent class", "Implements an interface", "Imports a package", "Defines a constructor"], "answer": "Inherits from a parent class"},
            {"question": "Which collection type does NOT allow duplicate elements in Java?", "options": ["Set", "List", "Array", "Map values"], "answer": "Set"},
            {"question": "What does 'System.out.println()' do?", "options": ["Prints text to the console with a new line", "Reads user input", "Writes to a file", "Throws an exception"], "answer": "Prints text to the console with a new line"},
            {"question": "Which keyword is used to inherit from a class in Java?", "options": ["extends", "inherits", "implements", "super"], "answer": "extends"},
            {"question": "What is the file extension for compiled Java bytecode?", "options": [".class", ".java", ".jar", ".exe"], "answer": ".class"},
            {"question": "What does 'public' mean as an access modifier in Java?", "options": ["Accessible from any other class", "Accessible only within the same class", "Accessible only within the same package", "Accessible only by subclasses"], "answer": "Accessible from any other class"},
            {"question": "Which loop is guaranteed to execute at least once in Java?", "options": ["do-while", "for", "while", "foreach"], "answer": "do-while"},
            {"question": "What does the 'this' keyword refer to in Java?", "options": ["The current object instance", "The parent class", "A static variable", "The main method"], "answer": "The current object instance"},
            {"question": "Which data type is used to store a single character in Java?", "options": ["char", "String", "byte", "text"], "answer": "char"},
            {"question": "What is the purpose of a constructor in Java?", "options": ["Initializes a new object when it's created", "Destroys an object", "Defines static fields", "Imports a package"], "answer": "Initializes a new object when it's created"},
            {"question": "Which keyword is used to implement an interface in Java?", "options": ["implements", "extends", "interface", "uses"], "answer": "implements"},
            {"question": "What does 'null' represent in Java?", "options": ["The absence of an object reference", "The number zero", "An empty string", "A false boolean value"], "answer": "The absence of an object reference"},
            {"question": "Which package must be imported to use 'Scanner' for user input?", "options": ["java.util", "java.io", "java.lang", "java.scanner"], "answer": "java.util"},
        ],
        "Intermediate": [
            {"question": "What is method overloading in Java?", "options": ["Defining multiple methods with the same name but different parameters", "Overriding a parent method", "Calling a method recursively", "Defining a method in an interface"], "answer": "Defining multiple methods with the same name but different parameters"},
            {"question": "What is the difference between an abstract class and an interface in Java?", "options": ["Abstract classes can have state and concrete methods; interfaces traditionally can't (pre-Java 8)", "They are identical", "Interfaces can have constructors", "Abstract classes can't have any methods"], "answer": "Abstract classes can have state and concrete methods; interfaces traditionally can't (pre-Java 8)"},
            {"question": "What does the 'super' keyword refer to?", "options": ["The parent class", "The current object instance", "A static class", "The main method"], "answer": "The parent class"},
            {"question": "What is a checked exception in Java?", "options": ["An exception that must be declared or handled at compile time", "An exception caught automatically by the JVM", "A runtime-only exception", "An exception that crashes the program"], "answer": "An exception that must be declared or handled at compile time"},
            {"question": "What does the 'static' keyword mean for a method?", "options": ["The method belongs to the class, not any instance", "The method can't be overridden", "The method runs only once", "The method is private"], "answer": "The method belongs to the class, not any instance"},
            {"question": "What is Java's garbage collector responsible for?", "options": ["Automatically reclaiming memory from objects no longer referenced", "Compiling Java code", "Managing thread priorities", "Formatting output"], "answer": "Automatically reclaiming memory from objects no longer referenced"},
            {"question": "What does 'ArrayList' provide that a plain array doesn't?", "options": ["A dynamically resizable list", "Faster fixed-size access", "Built-in sorting only", "Thread safety"], "answer": "A dynamically resizable list"},
            {"question": "What is an interface used for in Java?", "options": ["Defining a contract of methods a class must implement", "Storing instance variables", "Creating object instances directly", "Managing memory"], "answer": "Defining a contract of methods a class must implement"},
            {"question": "What does the 'try-with-resources' statement do?", "options": ["Automatically closes resources like streams when the block exits", "Retries a failed operation", "Catches all exceptions silently", "Locks a resource for thread safety"], "answer": "Automatically closes resources like streams when the block exits"},
            {"question": "What is the purpose of the 'equals()' method in Java?", "options": ["Compares the logical content/value of two objects", "Compares object memory addresses", "Converts an object to a string", "Clones an object"], "answer": "Compares the logical content/value of two objects"},
            {"question": "What is polymorphism in Java?", "options": ["The ability of an object to take many forms, often via method overriding", "Defining multiple constructors", "Using multiple inheritance", "Compiling code multiple times"], "answer": "The ability of an object to take many forms, often via method overriding"},
            {"question": "What does the 'final' keyword do when applied to a variable?", "options": ["Prevents the variable from being reassigned after initialization", "Marks the variable as static", "Hides the variable from subclasses", "Makes the variable thread-safe automatically"], "answer": "Prevents the variable from being reassigned after initialization"},
            {"question": "What is the purpose of Java Generics?", "options": ["Enables classes and methods to operate on typed parameters, providing compile-time type safety", "Speeds up garbage collection", "Allows dynamic typing like Python", "Replaces interfaces entirely"], "answer": "Enables classes and methods to operate on typed parameters, providing compile-time type safety"},
            {"question": "What does 'HashMap' provide in Java?", "options": ["A key-value data structure with average O(1) lookup", "An ordered list of unique elements", "A thread-safe map by default", "A fixed-size array of pairs"], "answer": "A key-value data structure with average O(1) lookup"},
            {"question": "What is autoboxing in Java?", "options": ["Automatic conversion between a primitive type and its corresponding wrapper class", "Automatically packaging classes into JAR files", "Wrapping exceptions automatically", "Boxing UI components automatically"], "answer": "Automatic conversion between a primitive type and its corresponding wrapper class"},
            {"question": "What does the 'finally' block guarantee in Java exception handling?", "options": ["It always executes, whether or not an exception was thrown", "It only executes if an exception occurs", "It replaces the catch block", "It prevents exceptions from propagating"], "answer": "It always executes, whether or not an exception was thrown"},
            {"question": "What is the purpose of the 'Comparable' interface in Java?", "options": ["Defines a natural ordering for objects via compareTo()", "Compares object memory addresses", "Enables objects to be cloned", "Allows objects to be serialized"], "answer": "Defines a natural ordering for objects via compareTo()"},
            {"question": "What does 'instanceof' check in Java?", "options": ["Whether an object is an instance of a specified class or interface", "Whether two objects have equal values", "Whether a method exists on an object", "Whether a variable is null"], "answer": "Whether an object is an instance of a specified class or interface"},
            {"question": "What is the purpose of access modifiers like 'protected' in Java?", "options": ["Restricts visibility to the same package and subclasses", "Makes a member fully public", "Hides a member from the entire program", "Marks a member as immutable"], "answer": "Restricts visibility to the same package and subclasses"},
            {"question": "What does the Java Collections 'Stream' API enable?", "options": ["Functional-style operations like map, filter, and reduce on sequences of elements", "Reading files as byte streams only", "Sorting arrays in place", "Managing thread pools"], "answer": "Functional-style operations like map, filter, and reduce on sequences of elements"},
        ],
        "Advanced": [
            {"question": "What is the Java Memory Model primarily concerned with?", "options": ["Defining how threads interact through memory, including visibility and ordering of writes", "Garbage collection algorithms only", "Disk I/O buffering", "Class loading order"], "answer": "Defining how threads interact through memory, including visibility and ordering of writes"},
            {"question": "What does the 'volatile' keyword guarantee in Java?", "options": ["Visibility of a variable's latest value across threads", "Atomicity of compound operations", "Thread-exclusive access", "Immutability of the variable"], "answer": "Visibility of a variable's latest value across threads"},
            {"question": "What is type erasure in Java generics?", "options": ["Generic type information is removed at compile time, replaced with raw types/casts", "Generics are erased at runtime by the garbage collector", "A way to delete unused generic classes", "An error caused by mismatched generic types"], "answer": "Generic type information is removed at compile time, replaced with raw types/casts"},
            {"question": "What is the difference between '==' and 'equals()' for objects in Java?", "options": ["'==' compares references; 'equals()' compares logical equality (if overridden)", "They always behave identically", "'equals()' compares references; '==' compares values", "'==' is only for primitives and never compiles for objects"], "answer": "'==' compares references; 'equals()' compares logical equality (if overridden)"},
            {"question": "What is a deadlock in the context of Java concurrency?", "options": ["Two or more threads waiting on each other indefinitely for locks they hold", "A thread that never starts", "A method that never returns", "An infinite loop in a single thread"], "answer": "Two or more threads waiting on each other indefinitely for locks they hold"},
            {"question": "What does the JIT (Just-In-Time) compiler do in the JVM?", "options": ["Compiles bytecode to native machine code at runtime for performance", "Compiles Java source to bytecode", "Interprets bytecode line by line only", "Manages garbage collection"], "answer": "Compiles bytecode to native machine code at runtime for performance"},
            {"question": "What is the purpose of 'java.util.concurrent.ExecutorService'?", "options": ["Manages a pool of threads for executing asynchronous tasks", "Synchronizes static variables", "Replaces the garbage collector", "Compiles classes concurrently"], "answer": "Manages a pool of threads for executing asynchronous tasks"},
            {"question": "What does 'CompletableFuture' enable in modern Java?", "options": ["Composable, non-blocking asynchronous computation pipelines", "Synchronous blocking calls only", "Compile-time future value prediction", "Garbage collection scheduling"], "answer": "Composable, non-blocking asynchronous computation pipelines"},
            {"question": "What is the purpose of the 'synchronized' keyword in Java?", "options": ["Ensures only one thread can execute a block/method on an object at a time", "Speeds up method execution", "Marks a method as static", "Prevents a method from being overridden"], "answer": "Ensures only one thread can execute a block/method on an object at a time"},
            {"question": "What does the 'transient' keyword do to a field in Java?", "options": ["Excludes the field from default Java serialization", "Makes the field thread-safe", "Marks the field as constant", "Forces the field to be garbage collected immediately"], "answer": "Excludes the field from default Java serialization"},
            {"question": "What is a PhantomReference used for in Java's reference types?", "options": ["Tracking objects after they've become unreachable, mainly for cleanup actions post-finalization", "Strong references that prevent GC", "References that are collected immediately", "References used only for arrays"], "answer": "Tracking objects after they've become unreachable, mainly for cleanup actions post-finalization"},
            {"question": "What does the 'fork/join' framework in Java optimize for?", "options": ["Recursively splitting tasks into smaller subtasks executed in parallel and combining results", "Sequential I/O operations", "Single-threaded batch processing", "Garbage collection tuning"], "answer": "Recursively splitting tasks into smaller subtasks executed in parallel and combining results"},
            {"question": "What is class loading in the JVM responsible for?", "options": ["Locating, loading, linking, and initializing classes at runtime", "Compiling Java source into bytecode", "Allocating heap memory only", "Managing thread priorities"], "answer": "Locating, loading, linking, and initializing classes at runtime"},
            {"question": "What does the 'ThreadLocal' class provide in Java?", "options": ["Variables that are isolated per-thread, avoiding shared mutable state", "A pool of reusable threads", "A way to synchronize threads", "A static singleton instance"], "answer": "Variables that are isolated per-thread, avoiding shared mutable state"},
            {"question": "What is escape analysis in JVM optimization?", "options": ["Determining if an object can be allocated on the stack instead of the heap because it doesn't escape its scope", "Detecting infinite loops at compile time", "Analyzing exception stack traces", "Profiling memory leaks"], "answer": "Determining if an object can be allocated on the stack instead of the heap because it doesn't escape its scope"},
            {"question": "What does the 'happens-before' relationship describe in the Java Memory Model?", "options": ["A guarantee that operations before a certain point are visible to operations after it across threads", "The order methods are declared in a class", "The order classes are loaded", "The compile order of source files"], "answer": "A guarantee that operations before a certain point are visible to operations after it across threads"},
            {"question": "What is the purpose of 'VarHandle' introduced in Java 9?", "options": ["Provides low-level, type-safe access to variables with fine-grained memory ordering control", "Replaces all reflection APIs", "Manages variable scoping in lambdas", "Defines variable-length arrays"], "answer": "Provides low-level, type-safe access to variables with fine-grained memory ordering control"},
            {"question": "What does 'sealed' classes (Java 17+) restrict?", "options": ["Which classes or interfaces may extend or implement them", "The number of instances that can be created", "Access to private fields", "The size of the class file"], "answer": "Which classes or interfaces may extend or implement them"},
            {"question": "What is the purpose of off-heap memory in advanced Java applications?", "options": ["Storing data outside the JVM heap to reduce garbage collection pressure", "Storing data permanently on disk", "Replacing the stack entirely", "Encrypting sensitive data automatically"], "answer": "Storing data outside the JVM heap to reduce garbage collection pressure"},
            {"question": "What does 'Unsafe' (or its successors) allow in low-level Java code?", "options": ["Direct memory access and manipulation bypassing normal safety checks", "Safe multi-threaded collection access", "Automatic exception suppression", "Bypassing the class loader entirely"], "answer": "Direct memory access and manipulation bypassing normal safety checks"},
        ],
    },

    "HTML": {
        "Beginner": [
            {"question": "What does HTML stand for?", "options": ["HyperText Markup Language", "HighText Machine Language", "HyperTransfer Markup Language", "Home Tool Markup Language"], "answer": "HyperText Markup Language"},
            {"question": "Which tag is used to create a hyperlink?", "options": ["<a>", "<link>", "<href>", "<url>"], "answer": "<a>"},
            {"question": "Which tag defines the largest heading?", "options": ["<h1>", "<h6>", "<head>", "<heading>"], "answer": "<h1>"},
            {"question": "Which attribute specifies an image's source URL?", "options": ["src", "href", "link", "url"], "answer": "src"},
            {"question": "Which tag is used to create an unordered list?", "options": ["<ul>", "<ol>", "<li>", "<list>"], "answer": "<ul>"},
            {"question": "What is the correct HTML element for inserting a line break?", "options": ["<br>", "<lb>", "<break>", "<newline>"], "answer": "<br>"},
            {"question": "Which tag is used to embed a table in HTML?", "options": ["<table>", "<grid>", "<tab>", "<rows>"], "answer": "<table>"},
            {"question": "What does the 'alt' attribute on an <img> tag provide?", "options": ["Alternative text if the image can't be displayed", "The image's alignment", "The image's file size", "A link target"], "answer": "Alternative text if the image can't be displayed"},
            {"question": "Which tag is used to create a form in HTML?", "options": ["<form>", "<input>", "<field>", "<data>"], "answer": "<form>"},
            {"question": "What is the correct doctype declaration for HTML5?", "options": ["<!DOCTYPE html>", "<!DOCTYPE HTML5>", "<DOCTYPE html5>", "<html5>"], "answer": "<!DOCTYPE html>"},
            {"question": "Which tag defines the title shown in a browser's tab?", "options": ["<title>", "<head>", "<header>", "<caption>"], "answer": "<title>"},
            {"question": "Which tag is used to embed a video in HTML5?", "options": ["<video>", "<movie>", "<media>", "<vid>"], "answer": "<video>"},
            {"question": "What attribute makes an input field read-only?", "options": ["readonly", "disabled", "locked", "static"], "answer": "readonly"},
            {"question": "Which tag creates a dropdown list in HTML?", "options": ["<select>", "<dropdown>", "<list>", "<options>"], "answer": "<select>"},
            {"question": "What does the <head> section of an HTML document typically contain?", "options": ["Metadata, title, and links to stylesheets/scripts", "Visible page content", "Footer information", "Form elements"], "answer": "Metadata, title, and links to stylesheets/scripts"},
            {"question": "Which attribute specifies where a link should open?", "options": ["target", "rel", "href", "open"], "answer": "target"},
            {"question": "Which tag is used to group related form elements?", "options": ["<fieldset>", "<group>", "<section>", "<formgroup>"], "answer": "<fieldset>"},
            {"question": "What does the <strong> tag indicate in HTML?", "options": ["Text with strong importance, typically rendered bold", "Text that should be underlined", "Text in italics", "A heading level"], "answer": "Text with strong importance, typically rendered bold"},
            {"question": "Which character entity represents a non-breaking space in HTML?", "options": ["&nbsp;", "&space;", "&blank;", "&sp;"], "answer": "&nbsp;"},
            {"question": "Which tag defines a navigation section in HTML5?", "options": ["<nav>", "<navigate>", "<navbar>", "<links>"], "answer": "<nav>"},
        ],
        "Intermediate": [
            {"question": "What is the purpose of semantic HTML elements like <article> and <section>?", "options": ["They describe the meaning/structure of content for accessibility and SEO", "They add default CSS styling", "They are faster to render than <div>", "They only work with JavaScript"], "answer": "They describe the meaning/structure of content for accessibility and SEO"},
            {"question": "What does the 'defer' attribute do on a <script> tag?", "options": ["Delays script execution until after the document is parsed", "Loads the script before the DOM exists", "Blocks all rendering immediately", "Disables the script entirely"], "answer": "Delays script execution until after the document is parsed"},
            {"question": "What is the difference between 'id' and 'class' attributes?", "options": ["'id' is unique per element; 'class' can be reused across many elements", "'class' is unique; 'id' can repeat", "They are functionally identical", "'id' is only for forms"], "answer": "'id' is unique per element; 'class' can be reused across many elements"},
            {"question": "What does the <meta name='viewport'> tag control?", "options": ["How a page is scaled and sized on mobile devices", "The page's SEO keywords", "The page's character encoding", "The page's favicon"], "answer": "How a page is scaled and sized on mobile devices"},
            {"question": "What is the purpose of the 'data-*' attributes in HTML5?", "options": ["Store custom data private to the page/app on an element", "Define database connections", "Validate form fields", "Set element dimensions"], "answer": "Store custom data private to the page/app on an element"},
            {"question": "What does the <canvas> element allow you to do?", "options": ["Draw graphics dynamically via JavaScript", "Embed a video player", "Create a styled table", "Add a scrollable text area"], "answer": "Draw graphics dynamically via JavaScript"},
            {"question": "What is the purpose of ARIA attributes in HTML?", "options": ["Improve accessibility for assistive technologies like screen readers", "Add animations to elements", "Validate HTML syntax", "Compress page load time"], "answer": "Improve accessibility for assistive technologies like screen readers"},
            {"question": "What does the 'required' attribute do on an input field?", "options": ["Prevents form submission until the field is filled", "Hides the field until filled", "Auto-fills the field", "Disables the field"], "answer": "Prevents form submission until the field is filled"},
            {"question": "What is the difference between <section> and <div>?", "options": ["<section> carries semantic meaning about grouped content; <div> is purely generic", "<div> is semantic, <section> is not", "They cannot both exist on the same page", "<section> requires JavaScript"], "answer": "<section> carries semantic meaning about grouped content; <div> is purely generic"},
            {"question": "What does the <template> element do?", "options": ["Holds HTML that isn't rendered until activated via JavaScript", "Defines a page layout for printing", "Creates a reusable CSS theme", "Sets the page's default font"], "answer": "Holds HTML that isn't rendered until activated via JavaScript"},
            {"question": "What is the purpose of the 'srcset' attribute on an <img> tag?", "options": ["Provides multiple image sources for different screen resolutions/sizes", "Sets a fallback image source", "Defines the image's alt text in multiple languages", "Specifies image compression level"], "answer": "Provides multiple image sources for different screen resolutions/sizes"},
            {"question": "What does the <picture> element allow you to do?", "options": ["Specify multiple image sources and let the browser pick the most appropriate one", "Add captions below images", "Apply CSS filters to images", "Lazy-load images automatically"], "answer": "Specify multiple image sources and let the browser pick the most appropriate one"},
            {"question": "What is the purpose of the 'form' attribute on an input element?", "options": ["Associates the input with a form elsewhere in the document by id", "Validates the input automatically", "Styles the input like a form", "Disables the input inside forms"], "answer": "Associates the input with a form elsewhere in the document by id"},
            {"question": "What does setting 'contenteditable=\"true\"' on an element do?", "options": ["Makes the element's content directly editable by the user in the browser", "Marks the element as a form field", "Enables drag-and-drop on the element", "Allows the element to be deleted"], "answer": "Makes the element's content directly editable by the user in the browser"},
            {"question": "What is the purpose of the <iframe> element?", "options": ["Embeds another HTML document within the current page", "Creates an inline image gallery", "Defines an internal frame for CSS layout", "Wraps form elements"], "answer": "Embeds another HTML document within the current page"},
            {"question": "What does the 'pattern' attribute on an input field specify?", "options": ["A regular expression the input's value must match to be valid", "The placeholder text pattern", "A CSS background pattern", "The input's autocomplete behavior"], "answer": "A regular expression the input's value must match to be valid"},
            {"question": "What is the difference between block-level and inline elements in HTML?", "options": ["Block-level elements start on a new line and take full width; inline elements flow within text", "Inline elements always have a fixed width; block elements don't", "They are rendered identically by default", "Block elements cannot contain other elements"], "answer": "Block-level elements start on a new line and take full width; inline elements flow within text"},
            {"question": "What does the <details> and <summary> combination provide?", "options": ["A native collapsible disclosure widget without JavaScript", "A tooltip on hover", "A modal dialog box", "A progress indicator"], "answer": "A native collapsible disclosure widget without JavaScript"},
            {"question": "What is the purpose of the 'download' attribute on an <a> tag?", "options": ["Prompts the browser to download the linked resource instead of navigating to it", "Compresses the linked file", "Validates the download link", "Opens the link in a new tab"], "answer": "Prompts the browser to download the linked resource instead of navigating to it"},
            {"question": "What does the <progress> element represent?", "options": ["The completion progress of a task, such as a download", "A loading spinner animation", "A range input slider", "A countdown timer"], "answer": "The completion progress of a task, such as a download"},
        ],
        "Advanced": [
            {"question": "What is the Shadow DOM used for?", "options": ["Encapsulating a component's DOM and styles from the rest of the page", "Rendering hidden elements for SEO", "Creating dark-mode themes", "Improving HTML parsing speed"], "answer": "Encapsulating a component's DOM and styles from the rest of the page"},
            {"question": "What does the 'loading=\"lazy\"' attribute do on an <img> tag?", "options": ["Defers loading the image until it's near the viewport", "Loads the image at the lowest possible quality", "Disables the image on slow connections", "Loads the image only on hover"], "answer": "Defers loading the image until it's near the viewport"},
            {"question": "What is a Web Component, broadly?", "options": ["A reusable custom element built from Shadow DOM, custom elements, and templates", "Any element created with a JavaScript framework", "A built-in HTML tag like <header>", "A server-rendered HTML fragment"], "answer": "A reusable custom element built from Shadow DOM, custom elements, and templates"},
            {"question": "What does the 'Content-Security-Policy' meta tag/header help prevent?", "options": ["Cross-site scripting (XSS) by restricting allowed content sources", "Slow page load times", "Broken links", "Form validation errors"], "answer": "Cross-site scripting (XSS) by restricting allowed content sources"},
            {"question": "What is the purpose of 'rel=\"preload\"' on a <link> tag?", "options": ["Hints the browser to fetch a critical resource early, before it's discovered normally", "Prevents the resource from loading at all", "Loads the resource only after full page load", "Disables caching for the resource"], "answer": "Hints the browser to fetch a critical resource early, before it's discovered normally"},
            {"question": "How does the browser's critical rendering path relate to HTML structure?", "options": ["The order and placement of HTML/CSS/JS affects how soon the browser can paint content", "HTML has no effect on rendering speed", "Only CSS affects the rendering path", "It only matters for animations"], "answer": "The order and placement of HTML/CSS/JS affects how soon the browser can paint content"},
            {"question": "What is the difference between the 'async' and 'defer' script attributes?", "options": ["'async' runs as soon as downloaded (may block parsing briefly); 'defer' waits until parsing finishes", "They are functionally identical", "'defer' blocks rendering immediately; 'async' never does", "'async' only works on inline scripts"], "answer": "'async' runs as soon as downloaded (may block parsing briefly); 'defer' waits until parsing finishes"},
            {"question": "What does the 'integrity' attribute on a <script> or <link> tag provide?", "options": ["A cryptographic hash to verify the fetched resource hasn't been tampered with", "A version number for the resource", "A fallback URL if the resource fails", "Compression settings for the resource"], "answer": "A cryptographic hash to verify the fetched resource hasn't been tampered with"},
            {"question": "What is the purpose of resource hints like 'dns-prefetch' and 'preconnect'?", "options": ["Proactively resolving DNS or establishing connections early to reduce latency for upcoming requests", "Preventing certain domains from loading", "Caching DNS results permanently", "Blocking third-party scripts"], "answer": "Proactively resolving DNS or establishing connections early to reduce latency for upcoming requests"},
            {"question": "How does the browser's parser handle malformed/invalid HTML?", "options": ["It applies error-recovery rules to build a DOM tree as best it can rather than failing outright", "It refuses to render the page at all", "It silently drops the entire document", "It requires a strict XML-style parser to fail loudly"], "answer": "It applies error-recovery rules to build a DOM tree as best it can rather than failing outright"},
            {"question": "What is the purpose of the 'Permissions-Policy' header in relation to HTML features?", "options": ["Controls which browser features (camera, geolocation, etc.) a page or its iframes can use", "Sets file permissions on the server", "Manages cookie consent", "Restricts which users can view the page"], "answer": "Controls which browser features (camera, geolocation, etc.) a page or its iframes can use"},
            {"question": "What does 'sandbox' on an <iframe> restrict by default?", "options": ["Scripts, forms, popups, and same-origin access within the embedded document", "Only image loading", "Only CSS styling", "Only the iframe's dimensions"], "answer": "Scripts, forms, popups, and same-origin access within the embedded document"},
            {"question": "What is the role of the 'crossorigin' attribute on resource tags?", "options": ["Configures CORS settings for fetching cross-origin resources like scripts or fonts", "Disables cross-origin requests entirely", "Marks a resource as third-party", "Enables cross-tab communication"], "answer": "Configures CORS settings for fetching cross-origin resources like scripts or fonts"},
            {"question": "What does 'content-visibility: auto' (used via CSS but tied to HTML structure) optimize?", "options": ["Skips rendering work for off-screen content until it's needed", "Compresses HTML at the byte level", "Validates HTML structure automatically", "Replaces lazy loading for images only"], "answer": "Skips rendering work for off-screen content until it's needed"},
            {"question": "What is the significance of the 'inert' attribute on an HTML element?", "options": ["Makes the element and its descendants non-interactive and excluded from accessibility tools and tab order", "Disables CSS styling on the element", "Hides the element visually", "Prevents the element from being indexed by search engines"], "answer": "Makes the element and its descendants non-interactive and excluded from accessibility tools and tab order"},
            {"question": "What does declarative Shadow DOM enable that imperative Shadow DOM doesn't?", "options": ["Server-side rendered shadow roots that attach without running JavaScript", "Styling encapsulation only on the client", "Faster JavaScript execution", "Cross-browser compatibility for custom elements"], "answer": "Server-side rendered shadow roots that attach without running JavaScript"},
            {"question": "What does the 'fetchpriority' attribute on resource tags hint to the browser?", "options": ["The relative importance of a resource for prioritized loading", "The maximum file size allowed", "The number of retries on failure", "The cache duration of the resource"], "answer": "The relative importance of a resource for prioritized loading"},
            {"question": "What is the purpose of the 'autocomplete' attribute when set to 'off' on sensitive form fields?", "options": ["Prevents the browser from storing or suggesting previously entered values", "Disables the field entirely", "Hides the field from screen readers", "Forces manual validation only"], "answer": "Prevents the browser from storing or suggesting previously entered values"},
            {"question": "What does the HTML 'popover' attribute (in modern browsers) enable natively?", "options": ["Lightweight popover UI without custom JavaScript positioning logic", "A native browser extension popup", "A way to preload hidden images", "A built-in notification system"], "answer": "Lightweight popover UI without custom JavaScript positioning logic"},
            {"question": "What is the significance of the rel=noopener attribute on links opened in a new tab?", "options": ["Prevents the new page from accessing the opening window via window.opener, improving security", "Disables the link entirely", "Forces the link to open in the same tab", "Prevents the link from being indexed"], "answer": "Prevents the new page from accessing the opening window via window.opener, improving security"},
        ],
    },

    "Machine Learning": {
        "Beginner": [
            {"question": "What is supervised learning?", "options": ["Training a model on labeled input-output pairs", "Training a model with no labels at all", "Training a model through trial and error rewards", "Manually programming all decision rules"], "answer": "Training a model on labeled input-output pairs"},
            {"question": "What is the difference between classification and regression?", "options": ["Classification predicts categories; regression predicts continuous values", "They are the same task", "Regression only works on images", "Classification only works with neural networks"], "answer": "Classification predicts categories; regression predicts continuous values"},
            {"question": "What is a 'feature' in machine learning?", "options": ["An individual measurable input variable used for prediction", "The final prediction output", "A type of neural network layer", "A model's accuracy score"], "answer": "An individual measurable input variable used for prediction"},
            {"question": "What does 'overfitting' mean?", "options": ["A model learns the training data too well, including its noise, and performs poorly on new data", "A model that is too simple to learn anything", "A model that trains too quickly", "A model with too few features"], "answer": "A model learns the training data too well, including its noise, and performs poorly on new data"},
            {"question": "What is the purpose of splitting data into training and test sets?", "options": ["To evaluate how well the model generalizes to unseen data", "To make training faster", "To reduce the dataset's file size", "To remove duplicate rows"], "answer": "To evaluate how well the model generalizes to unseen data"},
            {"question": "What is unsupervised learning typically used for?", "options": ["Finding patterns or groupings in unlabeled data", "Predicting a known labeled outcome", "Playing games against an opponent", "Translating between languages only"], "answer": "Finding patterns or groupings in unlabeled data"},
            {"question": "What does 'accuracy' measure in a classification model?", "options": ["The proportion of correct predictions out of all predictions", "The speed of the model", "The size of the training set", "The number of features used"], "answer": "The proportion of correct predictions out of all predictions"},
            {"question": "What is a 'label' in a supervised learning dataset?", "options": ["The known correct output/answer for a given input", "A column name in the dataset", "A type of preprocessing step", "A hyperparameter setting"], "answer": "The known correct output/answer for a given input"},
            {"question": "Which of these is an example of a classification problem?", "options": ["Predicting whether an email is spam or not", "Predicting tomorrow's exact temperature", "Predicting a house's exact price", "Predicting total monthly sales revenue"], "answer": "Predicting whether an email is spam or not"},
            {"question": "What does 'training' a model mean?", "options": ["Adjusting the model's internal parameters using data to improve predictions", "Writing the model's code from scratch", "Deploying the model to a server", "Visualizing the model's outputs"], "answer": "Adjusting the model's internal parameters using data to improve predictions"},
            {"question": "What is a dataset's 'target variable'?", "options": ["The value a model is trying to predict", "A randomly chosen column", "The largest column in the dataset", "A column used only for visualization"], "answer": "The value a model is trying to predict"},
            {"question": "What does 'preprocessing' generally involve in an ML pipeline?", "options": ["Cleaning and transforming raw data before feeding it to a model", "Deploying a trained model", "Visualizing model results", "Selecting the final algorithm"], "answer": "Cleaning and transforming raw data before feeding it to a model"},
            {"question": "What is clustering an example of?", "options": ["Unsupervised learning", "Supervised learning", "Reinforcement learning", "Semi-structured querying"], "answer": "Unsupervised learning"},
            {"question": "What does a 'model' mean in machine learning?", "options": ["A mathematical representation learned from data to make predictions", "The dataset used for training", "A type of database schema", "A visualization library"], "answer": "A mathematical representation learned from data to make predictions"},
            {"question": "What is the purpose of a loss function?", "options": ["Measures how far a model's predictions are from the actual values", "Stores the trained model on disk", "Defines the dataset's structure", "Visualizes feature importance"], "answer": "Measures how far a model's predictions are from the actual values"},
            {"question": "What does 'k' represent in the k-Nearest Neighbors algorithm?", "options": ["The number of nearest data points considered when making a prediction", "The number of features in the dataset", "The number of classes to predict", "The size of the training set"], "answer": "The number of nearest data points considered when making a prediction"},
            {"question": "What is the purpose of a learning rate in training a model?", "options": ["Controls how much model parameters are adjusted with each update step", "Controls how many features are used", "Determines the size of the test set", "Sets the number of output classes"], "answer": "Controls how much model parameters are adjusted with each update step"},
            {"question": "What does 'recall' measure in a classification model?", "options": ["Of all actual positives, how many were correctly predicted", "Of all predicted positives, how many were correct", "The overall accuracy of the model", "The model's training speed"], "answer": "Of all actual positives, how many were correctly predicted"},
            {"question": "What is missing data handling, such as imputation, used for?", "options": ["Filling in or addressing absent values in a dataset before modeling", "Removing all columns with text data", "Speeding up the training process", "Visualizing outliers"], "answer": "Filling in or addressing absent values in a dataset before modeling"},
            {"question": "What is a 'hyperparameter' in machine learning?", "options": ["A configuration value set before training that controls the learning process", "A parameter learned automatically during training", "The final output prediction", "A type of evaluation metric"], "answer": "A configuration value set before training that controls the learning process"},
        ],
        "Intermediate": [
            {"question": "What is the bias-variance tradeoff?", "options": ["Balancing a model's simplicity (bias) against its sensitivity to training data (variance)", "Choosing between two different loss functions", "Balancing dataset size against training speed", "Trading off accuracy for interpretability only"], "answer": "Balancing a model's simplicity (bias) against its sensitivity to training data (variance)"},
            {"question": "What does cross-validation help estimate?", "options": ["How well a model is likely to generalize to unseen data", "The exact training time required", "The number of features to use", "The raw size of the dataset"], "answer": "How well a model is likely to generalize to unseen data"},
            {"question": "What is regularization used for?", "options": ["Penalizing model complexity to reduce overfitting", "Speeding up data loading", "Normalizing feature scales", "Increasing model variance intentionally"], "answer": "Penalizing model complexity to reduce overfitting"},
            {"question": "What is the purpose of a confusion matrix?", "options": ["Summarizing a classifier's correct and incorrect predictions per class", "Visualizing feature correlations", "Measuring training time", "Storing model hyperparameters"], "answer": "Summarizing a classifier's correct and incorrect predictions per class"},
            {"question": "What does 'feature scaling' (e.g. normalization) accomplish?", "options": ["Puts features on a comparable scale so no single feature dominates due to magnitude", "Removes irrelevant features automatically", "Converts categorical data to text", "Increases the number of features"], "answer": "Puts features on a comparable scale so no single feature dominates due to magnitude"},
            {"question": "What is an ensemble method like Random Forest?", "options": ["Combining predictions from multiple models to improve overall performance", "A single very deep decision tree", "A method that only works on images", "A way to reduce dataset size"], "answer": "Combining predictions from multiple models to improve overall performance"},
            {"question": "What is the purpose of a validation set, separate from the test set?", "options": ["Tuning hyperparameters without leaking information from the final test set", "Doubling the amount of training data", "Replacing the need for a test set", "Storing backup copies of the data"], "answer": "Tuning hyperparameters without leaking information from the final test set"},
            {"question": "What does 'precision' measure in classification?", "options": ["Of all positive predictions, how many were actually correct", "Of all actual positives, how many were predicted correctly", "Overall percentage of correct predictions", "The model's training speed"], "answer": "Of all positive predictions, how many were actually correct"},
            {"question": "What is gradient descent used for?", "options": ["Iteratively adjusting model parameters to minimize a loss function", "Splitting data into train/test sets", "Selecting which features to use", "Visualizing high-dimensional data"], "answer": "Iteratively adjusting model parameters to minimize a loss function"},
            {"question": "What is one-hot encoding used for?", "options": ["Converting categorical variables into a binary vector representation", "Scaling numeric features", "Removing missing values", "Compressing the dataset"], "answer": "Converting categorical variables into a binary vector representation"},
            {"question": "What is the purpose of a decision tree's 'max depth' hyperparameter?", "options": ["Limits how many levels the tree can grow, helping control overfitting", "Sets the number of leaves directly", "Determines training speed only", "Controls the number of features used"], "answer": "Limits how many levels the tree can grow, helping control overfitting"},
            {"question": "What does 'L2 regularization' (Ridge) penalize?", "options": ["The sum of squared magnitudes of model coefficients", "The number of training examples", "The number of features only", "The size of the test set"], "answer": "The sum of squared magnitudes of model coefficients"},
            {"question": "What is the main idea behind k-means clustering?", "options": ["Partitioning data into k groups by minimizing distance to each group's centroid", "Predicting a continuous target variable", "Classifying data using labeled examples", "Reducing the number of features via projection"], "answer": "Partitioning data into k groups by minimizing distance to each group's centroid"},
            {"question": "What does PCA (Principal Component Analysis) primarily achieve?", "options": ["Reduces dimensionality while preserving as much variance as possible", "Increases the number of features for better accuracy", "Removes duplicate rows from a dataset", "Balances class distribution in classification"], "answer": "Reduces dimensionality while preserving as much variance as possible"},
            {"question": "What is stratified sampling used for when splitting a dataset?", "options": ["Preserving the original class distribution in train/test splits", "Randomly shuffling rows without regard to labels", "Removing minority classes entirely", "Oversampling the majority class"], "answer": "Preserving the original class distribution in train/test splits"},
            {"question": "What does the F1 score combine?", "options": ["The harmonic mean of precision and recall", "Accuracy and training time", "The number of true negatives and positives", "Loss and learning rate"], "answer": "The harmonic mean of precision and recall"},
            {"question": "What is class imbalance in a classification dataset?", "options": ["A significant disproportion in the number of examples between classes", "When features have different scales", "When a model overfits the training data", "When the test set is larger than the training set"], "answer": "A significant disproportion in the number of examples between classes"},
            {"question": "What is the purpose of a learning curve plot?", "options": ["Visualizing model performance against training set size or epochs to diagnose bias/variance", "Showing the loss function's mathematical formula", "Plotting feature correlations", "Comparing two different algorithms' code complexity"], "answer": "Visualizing model performance against training set size or epochs to diagnose bias/variance"},
            {"question": "What does 'hyperparameter tuning' via grid search involve?", "options": ["Systematically testing combinations of hyperparameter values to find the best performing set", "Randomly initializing model weights", "Selecting features automatically", "Training multiple models on different datasets"], "answer": "Systematically testing combinations of hyperparameter values to find the best performing set"},
            {"question": "What is data leakage in a machine learning pipeline?", "options": ["Information from outside the training set inappropriately influencing the model, inflating performance estimates", "A security breach exposing training data", "Losing rows during preprocessing", "A bug that deletes model weights"], "answer": "Information from outside the training set inappropriately influencing the model, inflating performance estimates"},
        ],
        "Advanced": [
            {"question": "What is the curse of dimensionality?", "options": ["As the number of features grows, data becomes sparse and distance-based methods degrade", "A bug that occurs only in deep learning models", "A limit on how many models can be trained at once", "A rule that caps dataset size"], "answer": "As the number of features grows, data becomes sparse and distance-based methods degrade"},
            {"question": "What is the kernel trick in SVMs?", "options": ["Implicitly mapping data into a higher-dimensional space to make it linearly separable without computing the mapping explicitly", "A way to speed up training by reducing the dataset", "A method for selecting the best features", "A technique to compress the trained model"], "answer": "Implicitly mapping data into a higher-dimensional space to make it linearly separable without computing the mapping explicitly"},
            {"question": "What does the bias term in a model's gradient update typically NOT get?", "options": ["Regularization penalty (it's commonly excluded from L1/L2 regularization)", "An update at all during training", "A numeric value", "Stored in the model object"], "answer": "Regularization penalty (it's commonly excluded from L1/L2 regularization)"},
            {"question": "What is the difference between bagging and boosting?", "options": ["Bagging trains models independently in parallel; boosting trains them sequentially, each correcting the last", "They are identical ensemble techniques", "Boosting only works on regression; bagging only on classification", "Bagging requires labeled data; boosting doesn't"], "answer": "Bagging trains models independently in parallel; boosting trains them sequentially, each correcting the last"},
            {"question": "What is SHAP used for in machine learning?", "options": ["Explaining individual predictions by attributing contribution to each feature", "Speeding up gradient descent convergence", "Selecting the optimal number of clusters", "Normalizing categorical features"], "answer": "Explaining individual predictions by attributing contribution to each feature"},
            {"question": "What is concept drift in a deployed ML model?", "options": ["The statistical properties of the target variable change over time, degrading model performance", "A bug in the training pipeline", "A type of overfitting", "A method for hyperparameter tuning"], "answer": "The statistical properties of the target variable change over time, degrading model performance"},
            {"question": "What does the AUC-ROC metric represent?", "options": ["The model's ability to distinguish between classes across all classification thresholds", "The average training time per epoch", "The total number of features used", "The percentage of missing data"], "answer": "The model's ability to distinguish between classes across all classification thresholds"},
            {"question": "What is the purpose of early stopping during training?", "options": ["Halting training once validation performance stops improving, to prevent overfitting", "Speeding up data loading", "Reducing the number of features", "Increasing model capacity automatically"], "answer": "Halting training once validation performance stops improving, to prevent overfitting"},
            {"question": "What is the vanishing gradient problem in deep neural networks?", "options": ["Gradients become extremely small during backpropagation, slowing or stalling learning in early layers", "Gradients grow uncontrollably large, destabilizing training", "The loss function disappears during training", "The model loses its weights between epochs"], "answer": "Gradients become extremely small during backpropagation, slowing or stalling learning in early layers"},
            {"question": "What is the purpose of batch normalization in deep learning?", "options": ["Normalizing layer inputs to stabilize and speed up training", "Splitting data into mini-batches", "Reducing the number of layers needed", "Encrypting intermediate activations"], "answer": "Normalizing layer inputs to stabilize and speed up training"},
            {"question": "What does the attention mechanism in transformer models compute?", "options": ["Weighted relevance scores between elements of a sequence to focus on important parts", "A fixed positional encoding for tokens", "The gradient of the loss function", "A compressed embedding of the entire input"], "answer": "Weighted relevance scores between elements of a sequence to focus on important parts"},
            {"question": "What is transfer learning?", "options": ["Reusing a model trained on one task as a starting point for a related task", "Moving a trained model between servers", "Translating a model's code to another language", "Transferring data between training and test sets"], "answer": "Reusing a model trained on one task as a starting point for a related task"},
            {"question": "What is the purpose of dropout in neural network training?", "options": ["Randomly disabling neurons during training to reduce overfitting", "Increasing the learning rate dynamically", "Removing unnecessary layers permanently", "Compressing the trained model for deployment"], "answer": "Randomly disabling neurons during training to reduce overfitting"},
            {"question": "What does model calibration refer to in probabilistic classifiers?", "options": ["Ensuring predicted probabilities reflect true likelihoods of outcomes", "Adjusting the model's training speed", "Selecting the best subset of features", "Reducing the number of classes predicted"], "answer": "Ensuring predicted probabilities reflect true likelihoods of outcomes"},
            {"question": "What is the exploration-exploitation tradeoff in reinforcement learning?", "options": ["Balancing trying new actions to discover their value versus using known high-reward actions", "Balancing training speed against accuracy", "Choosing between supervised and unsupervised learning", "Balancing dataset size against model complexity"], "answer": "Balancing trying new actions to discover their value versus using known high-reward actions"},
            {"question": "What does adversarial robustness refer to in machine learning models?", "options": ["A model's resistance to small, intentionally crafted input perturbations meant to cause misclassification", "A model's resistance to missing data", "A model's training speed under load", "A model's ability to run on adversarial hardware"], "answer": "A model's resistance to small, intentionally crafted input perturbations meant to cause misclassification"},
            {"question": "What is the purpose of knowledge distillation?", "options": ["Training a smaller 'student' model to mimic a larger 'teacher' model's behavior", "Combining multiple datasets into one", "Distilling features down via PCA", "Removing noisy labels from a dataset"], "answer": "Training a smaller 'student' model to mimic a larger 'teacher' model's behavior"},
            {"question": "What does the term 'catastrophic forgetting' describe in continual learning?", "options": ["A model abruptly losing previously learned knowledge when trained on new tasks", "A sudden crash during training due to a bug", "Forgetting to save model checkpoints", "Losing the original training dataset"], "answer": "A model abruptly losing previously learned knowledge when trained on new tasks"},
            {"question": "What is the purpose of the Wasserstein distance in some GAN training objectives?", "options": ["Provides a smoother, more meaningful measure of distance between distributions than standard divergences", "Measures the size of the generator network", "Counts the number of training epochs needed", "Replaces the discriminator entirely"], "answer": "Provides a smoother, more meaningful measure of distance between distributions than standard divergences"},
            {"question": "What does 'federated learning' allow multiple devices to do?", "options": ["Collaboratively train a shared model while keeping their data local and private", "Share raw training data through a central server", "Run identical models with no communication", "Train models exclusively in the cloud"], "answer": "Collaboratively train a shared model while keeping their data local and private"},
        ],
    },

    "Git": {
        "Beginner": [
            {"question": "What command initializes a new Git repository?", "options": ["git init", "git start", "git new", "git create"], "answer": "git init"},
            {"question": "Which command stages changes for commit?", "options": ["git add", "git stage", "git commit", "git push"], "answer": "git add"},
            {"question": "Which command records staged changes to the repository?", "options": ["git commit", "git save", "git push", "git record"], "answer": "git commit"},
            {"question": "What does 'git status' show?", "options": ["The current state of the working directory and staging area", "The commit history", "The list of branches", "The remote repository URL"], "answer": "The current state of the working directory and staging area"},
            {"question": "Which command uploads local commits to a remote repository?", "options": ["git push", "git upload", "git send", "git commit --remote"], "answer": "git push"},
            {"question": "Which command downloads changes from a remote repository?", "options": ["git pull", "git fetch --merge", "git download", "git sync"], "answer": "git pull"},
            {"question": "What is a 'branch' in Git?", "options": ["An independent line of development within a repository", "A copy of the entire repository on another server", "A type of commit message", "A backup file"], "answer": "An independent line of development within a repository"},
            {"question": "Which command creates a new branch?", "options": ["git branch <name>", "git new-branch <name>", "git create <name>", "git checkout-new <name>"], "answer": "git branch <name>"},
            {"question": "What does 'git clone' do?", "options": ["Creates a local copy of a remote repository", "Merges two branches", "Deletes a repository", "Creates a backup branch"], "answer": "Creates a local copy of a remote repository"},
            {"question": "What is a '.gitignore' file used for?", "options": ["Specifying files/folders Git should not track", "Storing commit messages", "Listing all branches", "Configuring remote URLs"], "answer": "Specifying files/folders Git should not track"},
            {"question": "Which command shows the commit history of a repository?", "options": ["git log", "git history", "git commits", "git show-all"], "answer": "git log"},
            {"question": "What does 'git remote -v' display?", "options": ["The URLs of configured remote repositories", "A list of local branches", "The current commit hash", "Uncommitted file changes"], "answer": "The URLs of configured remote repositories"},
            {"question": "What is the default branch name commonly used in new Git repositories today?", "options": ["main", "master", "trunk", "default"], "answer": "main"},
            {"question": "Which command shows which files have been modified but not staged?", "options": ["git status", "git diff --staged", "git log", "git show"], "answer": "git status"},
            {"question": "What does 'git add .' do?", "options": ["Stages all changes in the current directory for commit", "Commits all changes immediately", "Creates a new branch", "Deletes untracked files"], "answer": "Stages all changes in the current directory for commit"},
            {"question": "Which command deletes a local branch in Git?", "options": ["git branch -d <branch>", "git delete <branch>", "git remove <branch>", "git rm <branch>"], "answer": "git branch -d <branch>"},
            {"question": "What does a Git 'commit message' describe?", "options": ["A short summary of what changes were made in that commit", "The branch the commit belongs to", "The author's email address", "The file size of the commit"], "answer": "A short summary of what changes were made in that commit"},
            {"question": "What is a 'remote' in Git?", "options": ["A version of the repository hosted elsewhere, like on GitHub", "A local backup folder", "A type of branch", "A configuration file"], "answer": "A version of the repository hosted elsewhere, like on GitHub"},
            {"question": "What does 'git config --global user.name' set?", "options": ["The name associated with your commits across all repositories", "The name of the current repository", "The name of the default branch", "The name of a remote"], "answer": "The name associated with your commits across all repositories"},
            {"question": "What does an untracked file mean in Git?", "options": ["A file in the working directory that Git is not yet tracking", "A file that has been deleted", "A file with merge conflicts", "A file ignored permanently"], "answer": "A file in the working directory that Git is not yet tracking"},
        ],
        "Intermediate": [
            {"question": "What is the difference between 'git merge' and 'git rebase'?", "options": ["Merge creates a new merge commit combining histories; rebase replays commits on top of another base", "They produce identical commit histories", "Rebase is only for remote branches", "Merge deletes the source branch automatically"], "answer": "Merge creates a new merge commit combining histories; rebase replays commits on top of another base"},
            {"question": "What does 'git stash' do?", "options": ["Temporarily shelves uncommitted changes so you can switch context", "Permanently deletes uncommitted changes", "Commits changes with a placeholder message", "Pushes changes to a temporary branch"], "answer": "Temporarily shelves uncommitted changes so you can switch context"},
            {"question": "What is a merge conflict?", "options": ["When Git can't automatically reconcile differing changes to the same lines", "An error that only occurs on the first commit", "A warning about an empty commit", "A conflict between two remote repositories' URLs"], "answer": "When Git can't automatically reconcile differing changes to the same lines"},
            {"question": "What does 'git revert' do, as opposed to 'git reset'?", "options": ["Creates a new commit that undoes a previous commit's changes, preserving history", "Permanently deletes commits from history", "Renames a commit", "Reverts only staged (not committed) changes"], "answer": "Creates a new commit that undoes a previous commit's changes, preserving history"},
            {"question": "What is the purpose of a pull request (PR)?", "options": ["Proposing changes from one branch for review before merging", "Forcefully pulling remote changes without review", "Deleting a remote branch", "Cloning a repository to a new location"], "answer": "Proposing changes from one branch for review before merging"},
            {"question": "What does 'git log' display?", "options": ["The commit history of the repository", "The list of staged files", "The current branch's remote URL", "The contents of .gitignore"], "answer": "The commit history of the repository"},
            {"question": "What is 'HEAD' in Git?", "options": ["A reference pointing to the current commit/branch you're working on", "The first commit ever made", "The remote repository's default branch", "A file storing commit messages"], "answer": "A reference pointing to the current commit/branch you're working on"},
            {"question": "What does 'git diff' show?", "options": ["The differences between commits, branches, or working directory and staging area", "The list of all branches", "The commit author's details", "The remote repository's size"], "answer": "The differences between commits, branches, or working directory and staging area"},
            {"question": "What is a 'fast-forward' merge?", "options": ["Moving a branch pointer forward when there's no divergent history to merge", "A merge that skips conflict resolution by force", "A merge that combines more than two branches at once", "A merge that only works on the main branch"], "answer": "Moving a branch pointer forward when there's no divergent history to merge"},
            {"question": "What does 'git checkout <branch>' do?", "options": ["Switches the working directory to the specified branch", "Permanently deletes the specified branch", "Merges the specified branch into main", "Pushes the specified branch to remote"], "answer": "Switches the working directory to the specified branch"},
            {"question": "What does 'git tag' allow you to do?", "options": ["Mark a specific commit, often for releases like v1.0", "Create a new remote", "Rename a branch", "Squash multiple commits"], "answer": "Mark a specific commit, often for releases like v1.0"},
            {"question": "What is the purpose of a '.gitattributes' file?", "options": ["Defines attributes for paths, such as line-ending normalization or diff behavior", "Lists ignored files", "Stores commit messages", "Configures remote URLs"], "answer": "Defines attributes for paths, such as line-ending normalization or diff behavior"},
            {"question": "What does 'git fetch' do differently from 'git pull'?", "options": ["Fetch downloads changes without merging them; pull fetches and merges automatically", "Fetch merges automatically; pull only downloads", "They are identical commands", "Fetch only works on the main branch"], "answer": "Fetch downloads changes without merging them; pull fetches and merges automatically"},
            {"question": "What is a 'detached HEAD' state in Git?", "options": ["When HEAD points directly to a commit instead of a branch", "When a repository has no commits", "When a branch has been deleted accidentally", "When a remote is unreachable"], "answer": "When HEAD points directly to a commit instead of a branch"},
            {"question": "What does 'git blame <file>' show?", "options": ["Which commit and author last modified each line of a file", "A list of bugs in the file", "The file's total number of commits", "A diff between two branches"], "answer": "Which commit and author last modified each line of a file"},
            {"question": "What is the purpose of branch protection rules on platforms like GitHub?", "options": ["Enforcing requirements like reviews or passing checks before merging into a branch", "Encrypting the branch's commit history", "Hiding a branch from collaborators", "Automatically deleting stale branches"], "answer": "Enforcing requirements like reviews or passing checks before merging into a branch"},
            {"question": "What does 'git commit --amend' do?", "options": ["Modifies the most recent commit, such as its message or staged changes", "Creates a brand-new commit on top", "Deletes the last commit permanently", "Reverts the last commit"], "answer": "Modifies the most recent commit, such as its message or staged changes"},
            {"question": "What is a 'fork' in the context of platforms like GitHub?", "options": ["A personal copy of someone else's repository under your own account", "A branch created locally", "A type of merge conflict", "A backup of a repository"], "answer": "A personal copy of someone else's repository under your own account"},
            {"question": "What does the '.git' folder contain?", "options": ["All the metadata and object database for the repository's history", "Only the most recent commit", "The compiled application", "A list of ignored files only"], "answer": "All the metadata and object database for the repository's history"},
            {"question": "What is the purpose of 'git stash pop'?", "options": ["Re-applies the most recently stashed changes and removes them from the stash list", "Deletes all stashes permanently", "Lists all stashes without applying any", "Creates a new stash"], "answer": "Re-applies the most recently stashed changes and removes them from the stash list"},
        ],
        "Advanced": [
            {"question": "What does 'git rebase -i' (interactive rebase) allow you to do?", "options": ["Reorder, squash, edit, or drop commits before replaying them onto a new base", "Automatically resolve all merge conflicts", "Push commits directly to production", "Create a new repository from scratch"], "answer": "Reorder, squash, edit, or drop commits before replaying them onto a new base"},
            {"question": "What is 'git bisect' used for?", "options": ["Binary-searching commit history to find which commit introduced a bug", "Splitting a branch into two equal halves", "Merging two unrelated repositories", "Comparing file sizes across commits"], "answer": "Binary-searching commit history to find which commit introduced a bug"},
            {"question": "What is the difference between 'git reset --soft' and 'git reset --hard'?", "options": ["--soft keeps changes staged; --hard discards all changes in the working directory and index", "--hard only affects remote branches", "--soft deletes commits permanently; --hard keeps them", "They behave identically on tracked files"], "answer": "--soft keeps changes staged; --hard discards all changes in the working directory and index"},
            {"question": "What does 'git cherry-pick' do?", "options": ["Applies the changes from a specific commit onto the current branch", "Deletes a specific commit from history entirely", "Merges every commit from another branch", "Creates a tag for a specific commit"], "answer": "Applies the changes from a specific commit onto the current branch"},
            {"question": "What is a Git submodule?", "options": ["A reference to a specific commit in another repository, embedded within a parent repository", "A built-in plugin system for Git", "A type of branch only used for hotfixes", "A compressed archive of a repository"], "answer": "A reference to a specific commit in another repository, embedded within a parent repository"},
            {"question": "What does 'git reflog' track?", "options": ["A log of where HEAD and branch references have pointed, even after resets/rebases", "The list of all remote repositories", "The size of each commit", "Tags applied to commits"], "answer": "A log of where HEAD and branch references have pointed, even after resets/rebases"},
            {"question": "What is the purpose of signing commits with GPG in Git?", "options": ["Cryptographically verifying the commit's author identity", "Compressing the commit object", "Encrypting the file contents", "Preventing the commit from being reverted"], "answer": "Cryptographically verifying the commit's author identity"},
            {"question": "What does 'git gc' (garbage collection) do?", "options": ["Compresses and cleans up unnecessary/unreachable objects to optimize repository size", "Deletes all untracked files", "Removes old branches automatically", "Resets the repository to its initial commit"], "answer": "Compresses and cleans up unnecessary/unreachable objects to optimize repository size"},
            {"question": "What does 'git filter-branch' (or modern 'git filter-repo') allow you to do?", "options": ["Rewrite repository history, such as removing a file from all past commits", "Filter which branches are visible locally", "Create filtered views of commit logs only", "Split a repository into multiple remotes"], "answer": "Rewrite repository history, such as removing a file from all past commits"},
            {"question": "What is the difference between a lightweight tag and an annotated tag in Git?", "options": ["Annotated tags are stored as full objects with metadata (author, message); lightweight tags are just pointers", "Lightweight tags can't be pushed to remotes", "Annotated tags can't be deleted", "They behave identically in every way"], "answer": "Annotated tags are stored as full objects with metadata (author, message); lightweight tags are just pointers"},
            {"question": "What is the purpose of Git hooks?", "options": ["Scripts that run automatically at points in the Git workflow, like pre-commit or post-merge", "A way to link two repositories permanently", "A mechanism for tagging releases", "A type of merge strategy"], "answer": "Scripts that run automatically at points in the Git workflow, like pre-commit or post-merge"},
            {"question": "How does Git's content-addressable storage identify objects?", "options": ["By the SHA-1 (or SHA-256) hash of their content", "By sequential integer IDs", "By file path alone", "By timestamp of creation"], "answer": "By the SHA-1 (or SHA-256) hash of their content"},
            {"question": "What is the purpose of 'git worktree'?", "options": ["Allows checking out multiple branches into separate working directories from one repository", "Tracks file changes across multiple repositories", "Merges multiple working trees into one", "Creates a backup of the working directory"], "answer": "Allows checking out multiple branches into separate working directories from one repository"},
            {"question": "What does the 'ours' or 'theirs' merge strategy option resolve?", "options": ["Automatically favors one side's changes entirely when conflicts can't be reconciled otherwise", "Always merges chronologically", "Deletes the conflicting files", "Reverts to the last common ancestor"], "answer": "Automatically favors one side's changes entirely when conflicts can't be reconciled otherwise"},
            {"question": "What is a 'shallow clone' in Git?", "options": ["A clone that retrieves only a limited number of recent commits to save time and space", "A clone missing the .git folder", "A clone of only the default branch's name", "A clone that excludes all binary files"], "answer": "A clone that retrieves only a limited number of recent commits to save time and space"},
            {"question": "What does 'git notes' allow you to attach to commits?", "options": ["Additional metadata or annotations without altering the commit itself", "A new branch pointer", "A signed certificate", "A compressed patch file"], "answer": "Additional metadata or annotations without altering the commit itself"},
            {"question": "What is the purpose of the Git 'packfile' format?", "options": ["Efficiently storing many objects together with delta compression to save space", "Storing only the latest commit", "Encrypting the repository", "Replacing the index/staging area"], "answer": "Efficiently storing many objects together with delta compression to save space"},
            {"question": "What does 'git rerere' (reuse recorded resolution) help with?", "options": ["Automatically reapplying previously recorded conflict resolutions for recurring conflicts", "Reverting every commit in a range", "Re-running CI pipelines on rebase", "Recovering deleted branches"], "answer": "Automatically reapplying previously recorded conflict resolutions for recurring conflicts"},
            {"question": "What is the purpose of signed tags in Git releases?", "options": ["Cryptographically verifying that a release tag was created by a trusted party", "Marking a tag as read-only", "Preventing the tag from being deleted", "Encrypting the tagged commit's content"], "answer": "Cryptographically verifying that a release tag was created by a trusted party"},
            {"question": "What does 'git maintenance' (or scheduled gc) help with in large repositories?", "options": ["Automatically running background optimization tasks like gc and repacking on a schedule", "Validating commit messages automatically", "Merging stale branches automatically", "Backing up the repository to the cloud"], "answer": "Automatically running background optimization tasks like gc and repacking on a schedule"},
        ],
    },

}
