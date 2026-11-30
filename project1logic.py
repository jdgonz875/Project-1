import csv
from PyQt6.QtWidgets import *
from project1gui import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.submitButton.clicked.connect(lambda: self.submit())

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