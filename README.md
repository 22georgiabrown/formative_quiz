# formative_quiz
Python quiz for formative

User Documentation:
Please see below guidance on how to use the Python Quiz about the Bank of England⭐!

Before Beginning, please ensure that you have installed Visual Studio Code on your laptop and installed Python from extensions.

Download the code from git and open it in VS code.

Open the terminal in the header and select ‘new terminal’, making sure that the terminal is in the folder where the code is saved.

Press the play button near the main chunk of code and answer the questions as they appear in the terminal, ensuring answers are in lower case (as the programme is case sensitive) and pressing enter after each one.

The quiz has 5 questions and once completed will display a ‘thank you’ message.

Technical Documentation:
This code uses functions, tuples and loops to create a five-question quiz. It begins by greeting the user before using a for loop to retrieve and display each question and its ser &corresponding answer from a list of tuples.

The 4 functions used were:

User() – Displays and welcome message, asks name and greets player
Ask_question() – Recieves question, displays it, collects the players response
Check_answer() – Checks if the answer inputted by the user matches the correct answer from the tuple, and produces a message based on if it is correct or incorrect.
Run_quiz() – Combines the functions and runs the for loop.
Alongside functions, I have also used list of tuples (storing the Q&A together), a for loop (repeating steps for all questions), conditional statements (marking the user answer) and parameters (passing the stored information).

Code Flow:

Questions and answers are passed through the for loop from the list -> the run_quiz function sends the question to the ask_question function (where it’ll allow the user to input an answer} -> the response is collected and stored as the user_answer -> the user_answer is compared to the correct_answer in the check_answer function (the correct_answer coming from the tuple) -> Correct/Incorrect is displayed to the user -> repeats for the other questions -> Quiz ended and ‘thank you message’.
