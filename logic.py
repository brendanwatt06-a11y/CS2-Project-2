from gui import Ui_MainWindow
from PyQt6.QtWidgets import QMainWindow
import random
import csv
import re
from PyQt6.QtCore import QTimer

class Hangman(QMainWindow, Ui_MainWindow):

    easy_file = 'easy.txt'
    medium_file = 'medium.txt'
    hard_file = 'hard.txt'
    scores_file = 'scores.csv'

    def __init__(self) -> None:
        '''Initialize gui for Hangman'''
        super().__init__()
        self.setupUi(self)
        self.stackedWidget.setCurrentWidget(self.page)

        self.__button_list = [self.a_radioButton, self.b_radioButton,
                        self.c_radioButton, self.d_radioButton,
                        self.e_radioButton, self.f_radioButton,
                        self.g_radioButton, self.h_radioButton,
                        self.i_radioButton, self.j_radioButton,
                        self.k_radioButton, self.l_radioButton,
                        self.m_radioButton, self.n_radioButton,
                        self.o_radioButton, self.p_radioButton,
                        self.q_radioButton, self.r_radioButton,
                        self.s_radioButton, self.t_radioButton,
                        self.u_radioButton, self.v_radioButton,
                        self.w_radioButton, self.x_radioButton,
                        self.y_radioButton, self.z_radioButton]
        
        self.__index_transfer = {0: self.one_label, 1: self.two_label, 2: self.three_label, 3: self.four_label, 4: self.five_label, 5: self.six_label}

        self.message_label.setStyleSheet('color: red;')
        self.message_label.setText('Choose a letter\nand click submit')
        self.seeyourscore_pushButton.hide()
        self.start_pushButton.clicked.connect(self.menu_window)
        self.submit_pushButton.clicked.connect(self.Hangman_sublogic)
        self.seeyourscore_pushButton.clicked.connect(self.scoreboard)
        self.retry_pushButton.clicked.connect(self.clear)

    def menu_window(self) -> tuple[str, str]:
        '''Display the menu window where the user can choose difficulty'''
        if self.easy_radioButton.isChecked():
            self.__difficulty_choice = 'easy'
            with open(self.easy_file, 'r') as file:
                self.__easylist = [line.strip() for line in file]
                self.__easyword = random.choice(self.__easylist)
            self.stackedWidget.setCurrentWidget(self.page_2)
            self.Hangman_game(self.__easyword, self.__difficulty_choice)
        elif self.medium_radioButton.isChecked():
            self.__difficulty_choice = 'medium'
            with open(self.medium_file, 'r') as file:
                self.__mediumlist = [line.strip() for line in file]
                self.__mediumword = random.choice(self.__mediumlist)
            self.stackedWidget.setCurrentWidget(self.page_2)
            self.Hangman_game(self.__mediumword, self.__difficulty_choice)
        elif self.hard_radioButton.isChecked():
            self.__difficulty_choice = 'hard'
            with open(self.hard_file, 'r') as file:
                self.__hardlist = [line.strip() for line in file]
                self.__hardword = random.choice(self.__hardlist)
            self.Hangman_game(self.__hardword, self.__difficulty_choice)
            self.stackedWidget.setCurrentWidget(self.page_2)

    def Hangman_game(self, word: str, difficulty: str) -> None:
        '''Main game logic for Hangman'''
        self.head_label.hide()
        self.body_label.hide()
        self.rightarm_label.hide()
        self.leftarm_label.hide()
        self.rightleg_label.hide()
        self.leftleg_label.hide()
        self.__word = word.upper()
        self.__difficulty = difficulty
        if self.__difficulty == 'easy':
            self.fiveunderscore_label.hide()
            self.five_label.setText('')
            self.sixunderscore_label.hide()
            self.six_label.setText('')
        elif self.__difficulty == 'medium':
            self.sixunderscore_label.hide()
            self.six_label.setText('')
        self.__guesses_left = 6


    def Hangman_sublogic(self) -> None:
        '''Logic for checking guesses after guess submit button is pressed'''
        for button in self.__button_list:
            if button.isChecked():
                self.__letter = button.text()
                if self.__letter in self.__word:
                    indexes = [i for i, letter in enumerate(self.__word) if letter == self.__letter]
                    for i in indexes:
                        self.__changeto_button = self.__index_transfer[i]
                        self.__changeto_button.setText(self.__letter)
                    if self.one_label.text() != '?' and self.two_label.text() != '?' and self.three_label.text() != '?' and self.four_label.text() != '?' and self.five_label.text() != '?' and self.six_label.text() != '?':
                        self.submit_pushButton.hide()
                        self.score() 
                else:
                    self.__guesses_left -= 1
                    self.construct_Hangman()
                    if self.__guesses_left == 0:
                        self.submit_pushButton.hide()
                        self.score()
                button.hide()
                button.setAutoExclusive(False)
                button.setChecked(False)
                button.setAutoExclusive(True)

    def construct_Hangman(self) -> None:
        '''Function that constructs Hangman as guesses left is evaluated'''
        if self.__guesses_left == 5:
            self.head_label.show()
        elif self.__guesses_left == 4:
            self.body_label.show()
        elif self.__guesses_left == 3:
            self.leftarm_label.show()
        elif self.__guesses_left == 2:
            self.rightarm_label.show()
        elif self.__guesses_left == 1:
            self.leftleg_label.show()
        elif self.__guesses_left == 0:
            self.rightleg_label.show()

    def score(self) -> None:
        '''Changes the second page to display a win or a loss notice,
          then allow the user to move onto the next page. Also handles
          the reading and writing.'''
        try:
            if self.__guesses_left == 0:
                self.message_label.setStyleSheet('color: red;')
                self.message_label.setText('YOU LOST!')
                self.seeyourscore_pushButton.show()
                with open(self.scores_file, 'r') as file:
                    self.__scores = [[int(val) for val in row] for row in csv.reader(file)]
                    if self.__difficulty == 'easy':
                        self.__scores[1][0] += 1
                    elif self.__difficulty == 'medium':
                        self.__scores[1][1] += 1
                    elif self.__difficulty == 'hard':
                        self.__scores[1][2] += 1
                with open(self.scores_file, 'w', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerows(self.__scores)
            else:
                self.message_label.setStyleSheet('color: blue;')
                self.message_label.setText('YOU WON!')
                self.seeyourscore_pushButton.show()
                with open(self.scores_file, 'r') as file:
                    self.__scores = [[int(val) for val in row] for row in csv.reader(file)]
                    if self.__difficulty == 'easy':
                        self.__scores[0][0] += 1
                    elif self.__difficulty == 'medium':
                        self.__scores[0][1] += 1
                    elif self.__difficulty == 'hard':
                        self.__scores[0][2] += 1
                with open(self.scores_file, 'w', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerows(self.__scores)
        except FileNotFoundError as FNFE:
            print('File Not Found')

    def scoreboard(self) -> None:
        '''Displays the scoreboard to keep track of wins and losses across difficulties and games.'''
        self.stackedWidget.setCurrentWidget(self.page_3)
        try:
            with open(self.scores_file, 'r') as file:
                self.__newscores = [[int(val) for val in row] for row in csv.reader(file)]
                self.spot1_label.setText(str(self.__newscores[0][0]))
                self.spot2_label.setText(str(self.__newscores[0][1]))
                self.spot3_label.setText(str(self.__newscores[0][2]))
                self.spot4_label.setText(str(self.__newscores[1][0]))
                self.spot5_label.setText(str(self.__newscores[1][1]))
                self.spot6_label.setText(str(self.__newscores[1][2]))
        except FileNotFoundError as FNFE:
            print('File Not Found')

    def clear(self) -> None:
        '''Clears all the variables that have been changed.'''
        self.stackedWidget.setCurrentWidget(self.page)
        self.medium_radioButton.setChecked(True)
        for button in self.__button_list:
            button.show()
        self.seeyourscore_pushButton.hide()
        self.message_label.setStyleSheet('color: red;')
        self.message_label.setText('Choose a letter\nand click submit')
        self.submit_pushButton.show()
        self.one_label.setText('?')
        self.two_label.setText('?')
        self.three_label.setText('?')
        self.four_label.setText('?')
        self.five_label.setText('?')
        self.six_label.setText('?')
        self.fiveunderscore_label.show()
        self.sixunderscore_label.show()






