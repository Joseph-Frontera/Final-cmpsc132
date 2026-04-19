import random
class NumberGuess:
    def __init__(self,min,max, attempt_num):
        self.min = min
        self.max = max
        self.number = 0
        self.attempt_num = attempt_num
        self.input = None
        self.record = []
        #intializing the list that holds all the past games, the number the min and max, and the attempt number
    def open_menu(self):
        #creating list to make it slightly more compact for the options to start, expandable toopla
        play_lst = ["play","start","go","begin"]
        option_lst = ["setting","settings","option","options"]
        records_lst = ["record", "records", "history"]
        help_lst = ["helper","help","helpy","helps"]
        exit_lst = ["stop", "exit", "quit","return"]

        #menu options
        print(f"Hello! What whould you like to do today \nType option you want to do \n     -Play-\n     -Settings-\n     -Records-\n     -Help-\n     -Quit-")
        #take user input
        self.input = input()

        
        #if option correlates with play start game
        if self.input.lower() in play_lst :
            self.main_game(self.attempt_num, self.min,self.max)
        elif self.input.lower() in option_lst:
            self.options()
        elif self.input.lower() in records_lst:
            self.records()
        elif self.input.lower() in help_lst:
            self.help()
        elif self.input.lower() in exit_lst:
            exit()
        else:
            return print("Type a valid command, if you need a list of commands type help"), self.open_menu()


    def main_game(self, attempts_allowed, min,max):
        #setting number up
        self.number = random.randint(self.min,self.max)

        #setting up vars and conditions
        exit_lst = ["stop", "exit", "quit","return"]
        attempt_no = 0
        guess = 0
        number = self.number
        game = []
        #list to add to dictionary when run is over

        print("\n NOTE: type stop, quit, or exit to end game early and go back to menu")
        print("\n- - - - - - - - - - -Game Start- - - - - - - - - - -\n")
        #starting test
        while guess != number and attempt_no < attempts_allowed:

            print(f"Input your guess(should be a whole number between {self.min} and {self.max}) {attempts_allowed-attempt_no} attempts left")
            #basic seperation of guesses providing the user what the guess should be between 
            guess = input()

            if guess.lower() not in exit_lst:
                #if the object isnt in the exit commands play game(probably inoptimal but it avoids the int check)
                try:
                    #checking that guess is integer ^
                    guess = int(guess)
                    if type(guess) == int and guess <= max  and guess >= min:
                        attempt_no += 1 
                        if guess < number:
                            game.append(f"{guess} too low")
                            print(f"Too low, guess again! \n attempts {attempt_no}")
                        elif guess > number :
                            game.append(f"{guess} too high")
                            print(f"Too high, guess again! \n attempts {attempt_no}")
                    else:
                        print(f"Please put a number between {min} and {max}")
                except ValueError:
                    #if not integer ^
                    print(f"Please put a number between {min} and {max}")
            else:
                break
            
        if str(guess).lower() in exit_lst:
            game.append("Exited")
            self.record.append(game)
            return print("Exiting...\n"), self.open_menu()
        
        #return based on exit ^
        elif guess != number:
            game.append(f"Lost answer {number}")
            self.record.append(game)
            return print(f"You ran out of attempts the correct answer was {number} better luck next time :( \n"),self.open_menu()
        #return based on loss ^
        else:
            game.append(f"{guess} correct")
            game.append(f"Won in {attempt_no} attempts")
            self.record.append(game)
            return print(f"{guess} was the number, you got it in {attempt_no} attempts :)\n"),self.open_menu()
        #return based on win ^
    
    
    def options(self):
        print(f"\nType aspect that needs changing \n     -Min-\n     -Max-\n     -Number of Attempts-\n     -Preset Difficulties-\n     -Return to Menu-")
        choice = input()
        #getting input for options provided
        min_lst = ["min", "minimum"]
        max_lst = ["max","maximum"]
        attempt_lst = ["number of attempts", "attempts", "attempt"]
        exit_lst = ["stop", "exit", "quit","return"]
        preset_lst = ["preset","preset difficulties","difficulty","difficulties"]

        
        # lists for all option choices to make sure a user can get where they need even without direct input
        if choice.lower() in min_lst:
            print("What do you want new min to be?\n")
            choice = input()
            try:
                self.min = int(choice)
                return print(f"New min is {self.min}\n"), self.options()
            #min choice if correct input

            except ValueError:
                return print(f"Please choose an integer for the min\n returning to options menu\n"), self.options()
            #min choice if incorrect input

        elif choice.lower() in max_lst:
            print("What do you want new max to be?\n")
            choice = input()
            try:
                self.max = int(choice)
                return print(f"New max is {self.max}\n"), self.options()
            #max choice if correct input
            
            except ValueError:
                return print(f"Please choose an integer for the max\n returning to options menu\n"), self.options()
            #max choice if incorrect input

        elif choice.lower() in attempt_lst:
            print("What do you want new attempt number to be?\n")
            choice = input()
            try:
                self.attempt_num = int(choice)
                return print(f"New attempt number is {self.attempt_num}\n"), self.options()
                #attempt choice if correct input
            
            except ValueError:
                return print(f"Please choose an integer for the attempt number\n returning to options menu\n"), self.options()
            #attempt choice if incorrect input
        
        elif choice.lower() in exit_lst:
            if self.min > self.max:
                temp = self.max
                self.max = self.min
                self.min = temp
                return print("Exiting to menu, min was high than max; because of this they will be swapped"), self.open_menu()
                #makes sure that min will always be lower than max
            else:
                return print("Exiting to menu"), self.open_menu()
                #return to main menu
        
        elif choice.lower() in preset_lst:
            easy_lst = ["easy", "easier","kinda easy","1"]
            medium_lst = ["mid", "medium", "middle","2"]
            hard_lst = ["hard", "difficult", "3"]
            very_hard_lst = ["very hard","veryhard","4","superhard","super hard"]
            imposible_lst = ["impossible","5","max"]
            #options for selecting difficulty

            print("Difficulty choices \n   1.Easy-(1-10) 5 attempts \n   2.Medium-(1-100) 10 attempts \n   3.Hard(1-1000) 20 attempts \n   4.Very Hard(1-2000) 20 attempts \n   5.Impossible(1-5000) 20 attempts")
            choice = input()
            if choice.lower() in easy_lst:
                self.attempt_num =5
                self.min = 1
                self.max = 10
                return print("Set preset for easy"), self.open_menu()
            #easy preset
            elif choice.lower() in medium_lst:
                self.attempt_num = 10
                self.min = 1
                self.max = 100
                return print("Set preset for medium"), self.open_menu()
            #medium preset
            elif choice.lower() in hard_lst:
                self.attempt_num = 20
                self.min = 1
                self.max = 1000
                return print("Set preset for hard"), self.open_menu()
            #hard preset
            elif choice.lower() in very_hard_lst:
                self.attempt_num = 20
                self.min = 1
                self.max = 2000
                return print("Set preset for very hard"), self.open_menu()
            #very hard preset
            elif choice.lower() in imposible_lst:
                self.attempt_num = 20
                self.min = 1
                self.max = 5000
                return print("Set preset for impossible"), self.open_menu()
            #impossible preset
            else:
                return print("Please select an option, use help in main menu if you are struggling with names\n"), self.options()
                #return to option if incorrect input

        else:
            return print("Please select an option, use help in main menu if you are struggling with names\n"), self.options()
            #edge case for if non option input
    def records(self):
        exit_lst = ["stop", "exit", "quit","return"]
        print("Here is a record of all of your games!\n")
        for element in self.record:
            print(f"{element}\n")
        #prints each attempt as stored in list
        prompt = input("Type exit when ready to got to main menu\n")
        if prompt in exit_lst:
            return print("Exiting...\n"), self.open_menu()
        else:
            return self.records()
        #checks to see if user wants to exit
    
    
    def help(self):
        exit_lst = ["stop", "exit", "quit","return"]
        print("""Welcome to the help page! \nOn this game you have to determine a randomly picked number, 
your guess will be show to be higher or lower than the number from there its up to you to try and find the number!""")
        print("Here is a list of acceptable commands for each option")
        print("""Guesses-must be an integer within the given range \nExit-Exit, Quit, Return, Stop 
Play Game-Play, Start, Go, Begin \nSettings-Options, Option, Settings, Setting \nRecords-Record, Records, History 
Help-Help, Helpy, Helper, Helps \nMin-Min,Minimum \nMax-Max,Maximum \nAttempt-Number of Attempts, Attempts, Attempt
Difficulty Presets-Preset, Preset Difficulties, Difficulty, Difficulties \nEasy-Easy, Easier, Kinda Easy, 1 
Medium-Medium, Mid, Middle, 2 \nHard-Hard, Diffcult, 3 \nVery Hard-Very Hard, Veryhard, Super Hard, Superhard, 4 
Impossible-Impossible, Max, 5""")
        #explaining the commands and rules for the game
        
        answer = input("Type exit command in to go back to main menu:\n")
        #taking user input for exit
        
        if answer in exit_lst:
            return print("Exiting..."), self.open_menu()
        else:
            return print("Exit command should be used to leave"), self.help()
        #if input is exit return to menu else restart the help


            



    
def Game():
    #creates basic attribures and runs game
    attempt_num_default = 10
    min_default = 1
    max_default = 100

    game = NumberGuess( min_default, max_default,attempt_num_default)
    game.open_menu()
   
if __name__ == "__main__":

    Game()