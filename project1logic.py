import csv
import os
from PyQt6.QtWidgets import *
from project1gui import *


class Logic(QMainWindow, Ui_MainWindow):
    """
    A class that represents the events initiated by the user in the gui and managing the gradebook.csv.
    """
    def __init__(self) -> None:
        """
        Method to set up the initial interface, default values for attempts, create lists for
        grouped widgets and inputs, and initiate events.
        """
        super().__init__()
        self.attempts = None
        self.setupUi(self)

        self.displayFinalScore.setVisible(False)
        self.labelError.setVisible(False)
        self.labelError.setStyleSheet("color: red")
        self.widgets_list = [self.buttonSubmit, self.score1, self.score2, self.score3, self.score4]
        self.score_list = [self.inputScore1, self.inputScore2, self.inputScore3, self.inputScore4]

        self.hide_widgets()

        self.inputAttempts.textChanged.connect(lambda: self.enter_attempts())
        self.buttonSubmit.clicked.connect(lambda: self.submit())


    def hide_widgets(self) -> None:
        """
        Method to hide specific widgets displayed in the GUI.
        """
        for widget in self.widgets_list:
            widget.setVisible(False)
        for widget in self.score_list:
            widget.clear()

    def enter_attempts(self) -> None:
        """
        Method to validate attempts input then make the relevant widgets visible.
        """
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


    def submit(self) -> None:
        """
        Method to validate name and score(s) input; calculate the average final grade based only off
        of the attempts entered; record the student's name, scores for each attempt, and final grade; then
        clear all input and reset the gui.
        """
        name = self.inputName.text().strip()
        if name == "":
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

            gradebook_scores = []
            final_scores = []
            for index, item in enumerate(self.score_list):
                score = item.text().strip()
                if score == "":
                    gradebook_scores.append(score)
                else:
                    final_scores.append(float(score))
                    gradebook_scores.append(score)


            final_grade = f"{round(sum(final_scores)/len(final_scores))}/100"

            file_exists = os.path.exists("gradebook.csv") and os.path.getsize("gradebook.csv") > 0

            with open("gradebook.csv", "a", newline="") as csvfile:
                gradebook = csv.writer(csvfile)

                if not file_exists:
                    gradebook.writerow(["Name", "Score 1", "Score 2", "Score 3", "Score 4", "Final Score"])
                gradebook.writerow([name, gradebook_scores[0], gradebook_scores[1], gradebook_scores[2], gradebook_scores[3], final_grade])

            self.displayFinalScore.setVisible(True)
            self.displayFinalScore.setText(final_grade)
            self.hide_widgets()
            self.inputName.clear()
            self.inputAttempts.clear()
            self.labelError.setText(f"")
            self.inputName.setFocus()

