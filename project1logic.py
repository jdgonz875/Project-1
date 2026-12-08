import csv
import os
from PyQt6.QtWidgets import *
from project1gui import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.gradebook_scores = None
        self.final_grade = None
        self.final_scores = None
        self.attempts = None
        self.name = None
        self.setupUi(self)

        self.displayFinalScore.setVisible(False)
        self.labelError.setVisible(False)
        self.labelError.setStyleSheet("color: red")
        self.widgets_list = [self.buttonSubmit, self.score1, self.score2, self.score3, self.score4]
        self.score_list = [self.inputScore1, self.inputScore2, self.inputScore3, self.inputScore4]

        self.hide_widgets()

        self.inputAttempts.textChanged.connect(lambda: self.enter_attempts())
        self.buttonSubmit.clicked.connect(lambda: self.submit())


    def hide_widgets(self):

        for widget in self.widgets_list:
            widget.setVisible(False)
        for widget in self.score_list:
            widget.clear()

    def enter_attempts(self):
        try:
            self.attempts = self.inputAttempts.text().strip()
            if self.attempts.isdigit() and (5 > int(self.attempts) > 0):
                for index, widget in enumerate(self.widgets_list):
                    if index < (int(self.attempts)+1):
                        widget.setVisible(True)
                    else:
                        widget.setVisible(False)
                        self.score_list[index-1].clear()

            if not self.attempts.isdigit():
                raise ValueError("Please enter a number between 1 and 4")
            elif int(self.attempts) < 1 or int(self.attempts) > 4:
                raise TypeError("Please enter a number between 1 and 4")
        except ValueError:
            self.labelError.setText(f"Please enter a number between 1 and 4")
            self.labelError.setVisible(True)
        except TypeError:
            self.labelError.setText(f"Please enter a number between 1 and 4")
            self.labelError.setVisible(True)
        else:
            self.labelError.setVisible(False)
            self.displayFinalScore.setVisible(False)


    def submit(self):
        self.name = self.inputName.text().strip()
        if self.name == "":
            self.labelError.setText(f"Please enter student's name")
            self.labelError.setVisible(True)
            return

        try:
            for index, item in enumerate(self.score_list):
                score = item.text().strip()
                if index < int(self.attempts) and score == "":
                    raise ValueError("Please enter valid score(s)")
                if score != "":
                    num_score = float(score)
                    if num_score < 0 or num_score > 100:
                        raise TypeError("Please enter score(s) between 0 and 100")
        except ValueError:
            self.labelError.setText(f"Please enter valid score(s)")
            self.labelError.setVisible(True)
        except TypeError:
            self.labelError.setText(f"Please enter score(s) between 0 and 100")
            self.labelError.setVisible(True)
        else:
            self.labelError.setVisible(False)

            self.gradebook_scores = []
            self.final_scores = []
            for index, item in enumerate(self.score_list):
                score = item.text().strip()
                if score == "":
                    self.gradebook_scores.append(score)
                else:
                    self.final_scores.append(float(score))
                    self.gradebook_scores.append(score)


            self.final_grade = f"{round(sum(self.final_scores)/len(self.final_scores))}/100"

            file_exists = os.path.exists("gradebook.csv") and os.path.getsize("gradebook.csv") > 0

            with open("gradebook.csv", "a", newline="") as csvfile:

                gradebook = csv.writer(csvfile)
                if not file_exists:
                    gradebook.writerow(["Name", "Score 1", "Score 2", "Score 3", "Score 4", "Final Score"])
                gradebook.writerow([self.name, self.gradebook_scores[0], self.gradebook_scores[1], self.gradebook_scores[2], self.gradebook_scores[3], self.final_grade])

            self.displayFinalScore.setVisible(True)
            self.displayFinalScore.setText(self.final_grade)
            self.hide_widgets()
            self.inputName.clear()
            self.inputAttempts.clear()
            self.labelError.setText(f"")
            self.inputName.setFocus()
            self.final_grade = []

