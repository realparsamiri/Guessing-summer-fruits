import sys
import random
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *

class Main_class(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("حدس میوه")
        self.setMinimumSize(300,300)
        
        self.initUI()
        self.Layout()
        
    def initUI(self):
        self.summerFruits = ["هندوانه","طالبی","خربزه","انگور","هلو","شلیل","آلو","زردآلو","گیلاس","آلبالو","انجیر","توت","خرمالو"]
        
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.label = QLabel(self)
        self.label.setText("حدس بزن:")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        
        self.guess = QLineEdit(self)
        self.guess.setObjectName("guess")
        self.guess.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.answer = QLineEdit(self)
        self.answer.setText("جواب")
        self.answer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.answer.setReadOnly(True)
        self.answer.setObjectName("answer")

        self.answerbtn = QPushButton(self, text="پاسخ دادن")
        self.answerbtn.clicked.connect(self.check_answer)
        self.answerbtn.setObjectName("btn")

        self.setStyleSheet("""
        #label{
           font-weight:bold;
           font-size:14pt;
         }
        #guess{
            background:#101010;
            margin-bottom:30px; 
            padding:10px;  
            font-weight:bold;
            font-size:14pt;
            color:white;   
         }              
        #answer{
            background:#202020;
            margin-bottom:30px; 
            padding:10px;  
            font-weight:bold;
            font-size:14pt;
            color:white;   
         }                         
         #btn{
            padding:10px; 
            font-weight:bold;
            font-size:14pt;   
            background:#0077ff;
            color:white;             
          }  
         #btn:hover{
            background:#3091ff; 
         }                                  
        """)

    def Layout(self):
        GridLayout = QGridLayout()
        self.central_widget.setLayout(GridLayout)
        GridLayout.addWidget(self.label, 1, 1)
        GridLayout.addWidget(self.guess, 2, 1)
        GridLayout.addWidget(self.answer, 3, 1)
        GridLayout.addWidget(self.answerbtn, 4, 1)

    def check_answer(self):
        self.chosen_fruit = None
        if self.chosen_fruit is None:
            self.chosen_fruit = random.choice(self.summerFruits)
    
        self.answer.setText(self.chosen_fruit)
        
        user_guess = self.guess.text()
        
        if user_guess == self.chosen_fruit:
            self.guess.setStyleSheet("""
            background:#101010;
            margin-bottom:30px; 
            padding:10px;  
            font-weight:bold;
            font-size:12pt;
            color:green;   
            """)
            self.answer.setText(f"آفرین! جواب درست بود: {self.chosen_fruit}")
        else:
            self.guess.setStyleSheet("""
            background:#101010;
            margin-bottom:30px; 
            padding:10px;  
            font-weight:bold;
            font-size:12pt;
            color:red;   
            """)
            self.answer.setText(f"غلط! جواب: {self.chosen_fruit}")

def main_window():
    app = QApplication(sys.argv)
    window = Main_class()
    window.show()
    sys.exit(app.exec())
    
if __name__ == "__main__":
    main_window()
