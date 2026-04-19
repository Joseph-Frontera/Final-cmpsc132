import random
class NumberGuess:
    def __init__(self,min,max, attempt_num):
        self.min = min
        self.max = max
        self.number = random.randint(self.min,self.max)
        self.attempt_num = attempt_num
        self.input = None
    def open_menu(self):
        #creating list to make it slightly more compact for the options to start, expandable toopla
        play_lst = ["play","start","go","begin"]
        option_lst = ["setting","settings"]

        #menu options
        print(f"Hello! What whould you like to do today \nType option you want to do \n     -Play-\n     -Settings-\n     -Records-\n     -Help-")
        #take user input
        self.input = input()

        
        #if option correlates with play start game
        if self.input.lower() in play_lst :
            self.main_game(self.attempt_num, self.min,self.max)
        elif self.input.lower() in option_lst:
            self.options()

            


    def main_game(self, attempts_allowed, min,max):
        #game is done might make a few additions later

        #setting up vars and conditions
        exit_lst = ["stop", "exit", "quit"]
        attempt_no = 0
        guess = 0
        number = self.number

        print("\n NOTE: type stop, quit, or exit to end game early and go back to menu")
        print("\n- - - - - - - - - - -Game Start- - - - - - - - - - -\n")
        #starting test
        while guess != number and attempt_no < attempts_allowed:

            print(f"Input your guess(should be a whole number between {self.min} and {self.max})")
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
                            print(f"Too low, guess again! \n attempts {attempt_no}")
                        elif guess > number :
                            print(f"Too high, guess again! \n attempts {attempt_no}")
                except ValueError:
                    #if not integer ^
                    print(f"please put a number between {min} and {max}")
            else:
                break
            
        if str(guess).lower() in exit_lst:
            return print("exiting...\n"), self.open_menu()
            #return based on exit ^
        elif guess != number:
            return print("you ran out of attempts better luck next time :( \n"),self.open_menu()
        #return based on loss ^
        else:
            return print(f"{guess} was the number, you got it in {attempt_no} attempts :)\n"),self.open_menu()
        #return based on win ^
    def options(self):
        


    
def Game():
    #createsbasic object and runs game
    attempt_num_default = 10
    min_default = 1
    max_default = 100

    game = NumberGuess( min_default, max_default,attempt_num_default)
    game.open_menu()
   
if __name__ == "__main__":

    Game()