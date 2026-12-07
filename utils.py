import pandas as pd


class Question:
    def __init__(self, question, answers, correct_answer, img):
        self.question = question
        self.answers = answers
        self.correct_answer = correct_answer
        self.img = img


def read_question(k):
    df = pd.read_csv("Exc4/TriviaApp/db_questions.csv")
    row = df.iloc[k]
    question = Question(row["question"],
                    [row["answer1"], row["answer2"], row["answer3"], row["answer4"]],
                    row["correctAnswer"],
                    row["img_file"])

    return question


def total_questions():
    df = pd.read_csv("Exc4/TriviaApp/db_questions.csv")
    num_rows = len(df)

    return num_rows
