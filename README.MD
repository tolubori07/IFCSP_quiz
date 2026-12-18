# User Doc
## Requirements
- To run the programme ensure that you have python 3.9.x installed minimum
- You are on MacOSX Big Sur or windows 10
## To run
- Clone this github repository 
- Navigate to the codebase directory in your terminal
- run `python3 main.py` on mac/linux or `python main.py` on windows
This programme runs in the terminal. After the user runs `python3 main.py` the user gets prompted by a greeting and a question is randomly selected and printed. If answered correctly they get a message that says "You know ball" else they get a message saying "Good effort, the correct answer was...". 
# Technical details and documentation
# Components
This programme takes on a procedural paradigm, leveraging python's multi-paradigm nature. As a result, the programme consists of 3 functions and 2 lists.
## Greeting function
The greeting functions prints the greeting to the user:
> Welcome to the NBA QUIZ
>  Let's test how much you know about the NBA
## The quiz function
The quiz function uses python's random package to select 1 of the 24 questions stored in the questions list. This is done by asking it to generate a random number between 0 and 23 and then selecting the question at that index in the list. The question is then used as a prompt in the input() used to capture the user's answer. The answer is then changed to lower case and compared against the lower case version of the correct answer.
To enforce users to answer questions, the quiz function makes use of a while loop that repeats a prompt to answer the question until some text has been input.

| Input                           | Output                                                          | Process                                     |
| ------------------------------- | --------------------------------------------------------------- | ------------------------------------------- |
| User answer from standard input | "You know ball!"/"Good effort, the correct answer was {answer}" | compare answer to correct answer from list. |
## Main function
Since this programme is taking on a procedural paradigm, there needs to be a main function. This function serves as the entry point for the programme and is where the other functions end up working together. It calls the greeting function and the quiz function. It is then called at the end of the programme. 
## Question and answer lists:
These contain the questions and the list of correct answers in corresponding indexes to their questions, that is to say for the question at index 1 in the questions list, its correct answer is also at index 1 in the answers list.
### Questions
``` python
questions = [
    "Can you name the MVP in the year 1982?",
    "Victor Wembanyama won the DPOY in 2026 averaging 3.1 blocks per game, can you name the last DPOY before him with at least 3 blocks?",
    "Russell Westbrook leads NBA history in triple-doubles with 209, Nikola Jokic is quickly catching up with 204 (early December 2026), who has the third highest amount?",
    "Who did Steph switch with when he switched on to Kyrie Irving for Kyrie's iconic 2016 Finals Game 7 dagger three?",
    "Can you name the NBA Finals MVP in 2010?",
    "Who holds the record for the most 10 block games in NBA history?",
    "Kobe Bryant scored 81 points in 2006, which team did he score them against?",
    "Wilt Chamberlain scored 100 points in a single game, who was the opponent?",
    "Who was the first unanimous MVP in NBA history?",
    "Can you name the number one overall pick in the 2003 NBA Draft?",
    "Who holds the record for the most career assists in NBA history?",
    "Which player has won the most NBA championships?",
    "Who grabbed the offensive rebound before Ray Allen's corner three in Game 6 of the 2013 Finals?",
    "Which team's 72-10 record did the Warriors break with their 73-9 season?",
    "Who won the MVP in 2011, becoming the youngest MVP ever?",
    "Can you name the NBA Finals MVP in 2004?",
    "Klay Thompson scored a record 37 points in a single quarter in 2015, who was it against?",
    "Who was the main defender contesting Kawhi Leonard's four-bounce buzzer beater in 2019?",
    "Damian Lillard waved goodbye to OKC after his 2019 series winner, who was guarding him?",
    "Tracy McGrady scored 13 points in 33 seconds in 2004, which team did he do it against?",
    "Who is the all-time leader in career blocks?",
    "Can you name the NBA Finals MVP in 2011?",
    "Who holds the record for the most career rebounds in NBA history?",
    "Which team drafted Kobe Bryant before trading him to the Lakers?",
]
```

### Answers
``` python
answers = [
    "Moses Malone",
    "Jaren Jackson Jr",
    "Oscar Robertson",
    "Klay Thompson",
    "Kobe Bryant",
    "Mark Eaton",
    "Toronto Raptors",
    "New York Knicks",
    "Stephen Curry",
    "LeBron James",
    "John Stockton",
    "Bill Russell",
    "Chris Bosh",
    "Chicago Bulls",
    "Derrick Rose",
    "Chauncey Billups",
    "Sacramento Kings",
    "Joel Embiid",
    "Paul George",
    "San Antonio Spurs",
    "Hakeem Olajuwon",
    "Dirk Nowitzki",
    "Wilt Chamberlain",
    "Charlotte Hornets",
]
```
