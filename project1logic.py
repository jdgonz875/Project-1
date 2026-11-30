import csv
from PyQt6.QtWidgets import *
from project1gui import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.labelError.setVisible(False)
        self.labelScore1.setVisible(False)
        self.labelScore2.setVisible(False)
        self.labelScore3.setVisible(False)
        self.labelScore4.setVisible(False)
        self.inputScore1.setVisible(False)
        self.inputScore2.setVisible(False)
        self.inputScore3.setVisible(False)
        self.inputScore4.setVisible(False)
        self.buttonSubmit.setVisible(False)
        self.labelFinalScore.setVisible(False)
        self.displayFinalScore.setVisible(False)

        self.inputAttempts.textChanged.connect(lambda: self.scoreRequest())
        self.buttonSubmit.clicked.connect(lambda: self.submit())

    def submit(self):
        try:
            name = self.nameInput.text().strip()
            age = self.ageInput.text().strip()
            status = self.statusGroup.checkedButton()
            if status is not None:
                status = status.text()
            else:
                status = "NA"

            if name == "":
                name = "Anonymous"

            if not age.isdigit():
                raise ValueError("Enter correct age value")
            elif int(age) < 0:
                raise TypeError("Enter correct age value")

        except ValueError:
            self.messageLabel.setText(f"Enter correct age value")
        except TypeError:
            self.messageLabel.setText(f"Enter correct age value")
        else:
            age = int(age) * 10
            with open("data.csv", "a", newline="") as csvfile:
                user_data = csv.writer(csvfile)
                user_data.writerow([name, age, status])

            self.nameInput.clear()
            self.ageInput.clear()
            if self.statusGroup.checkedButton() is not None:
                self.statusGroup.setExclusive(False)
                self.statusGroup.checkedButton().setChecked(False)
                self.statusGroup.setExclusive(True)
            self.messageLabel.setText(f"Please fill out all values")
            self.nameInput.setFocus()


    def scoreRequest(self):

        attempts = self.inputAttempts.text().strip()

        if attempts.isdigit() and (5 > int(attempts) > 0):
            if attempts == "1":
                self.labelScore1.setVisible(True)
                self.inputScore1.setVisible(True)
                self.buttonSubmit.setVisible(True)
            elif attempts == "2":
                self.labelScore1.setVisible(True)
                self.labelScore2.setVisible(True)
                self.inputScore1.setVisible(True)
                self.inputScore2.setVisible(True)
                self.buttonSubmit.setVisible(True)
            elif attempts == "3":
                self.labelError.setVisible(True)
                self.labelScore1.setVisible(True)
                self.labelScore2.setVisible(True)
                self.labelScore3.setVisible(True)
                self.inputScore1.setVisible(True)
                self.inputScore2.setVisible(True)
                self.inputScore3.setVisible(True)
                self.buttonSubmit.setVisible(True)
            elif attempts == "4":
                self.labelScore1.setVisible(True)
                self.labelScore2.setVisible(True)
                self.labelScore3.setVisible(True)
                self.labelScore4.setVisible(True)
                self.inputScore1.setVisible(True)
                self.inputScore2.setVisible(True)
                self.inputScore3.setVisible(True)
                self.inputScore4.setVisible(True)
                self.buttonSubmit.setVisible(True)
        else:
            self.labelError.setText(f"Please enter a number between 1 and 4.")
            self.labelError.setVisible(True)