import random


def greeting():
    print("Welcome to the NBA QUIZ\n")
    print("Let's test how much you know the NBA")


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


def quiz():
    question = random.randint(0, 23)
    answer = input(f"{questions[question]} ")
    if answer.lower() == answers[question].lower():
        print("\nCorrect! You know ball!")
    elif answer == "":
        answer = input("\nPlease answer the question: ")
        while answer == "":
            answer = input("\nPlease answer the question: ")
    else:
        print(f"Good effort, the correct answer was {answers[question]}")


def main():
    greeting()
    quiz()


main()
