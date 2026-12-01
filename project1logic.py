import csv
from PyQt6.QtWidgets import *
from project1gui import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.labelError.setVisible(False)
        self.widgets_list = [self.buttonSubmit, self.score1, self.score2, self.score3, self.score4]

        self.hide_widgets()

        self.inputAttempts.textChanged.connect(lambda: self.score_request())

    def submit(self):

        try:
            name = self.inputName.text().strip()
            attempts = self.inputAttempts.text().strip()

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



    def score_request(self):

        attempts = self.inputAttempts.text().strip()

        try:
            if attempts.isdigit() and (5 > int(attempts) > 0):
                for index, widget in enumerate(self.widgets_list):
                    if index < (int(attempts)+1):
                        widget.setVisible(True)
                    else:
                        widget.setVisible(False)

                self.buttonSubmit.clicked.connect(lambda: self.submit())

        except ValueError:
            self.labelError.setText(f"Please enter a number between 1 and 4.")
            self.labelError.setVisible(True)
        except TypeError:
            self.labelError.setText(f"Please enter a number between 1 and 4.")
            self.labelError.setVisible(True)
        else:
            self.labelError.setText(f"test")
            self.labelError.setVisible(True)


    def hide_widgets(self):

        for widget in self.widgets_list:
            widget.setVisible(False)
