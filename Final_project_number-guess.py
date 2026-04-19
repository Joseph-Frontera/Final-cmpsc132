import random
class NumberGuess:
    def __init__(self,min,max, attempt_num):
        self.min = min
        self.max = max
        self.attempt_num = attempt_num
        self.input = None
    def open_menu(self):
        #creating list to make it slightly more compact for the options to start, expandable toopla
        play_list = ["play","start","go","begin"]

        #menu options
        print(f"Hello! What whould you like to do today \nType option you want to do \n     -Play-\n     -Settings-\n     -Records-\n     -Help-")
        #take user input

        self.input = input()
        
        #if option correlates with play start game
        if self.input.lower() in play_list :
            self.main_game(self.attempt_num, self.min,self.max)

    def main_game(self, attempts_allowed, min,max):
        number = random.randrange(self.min,self.max)
        exit_lst = ["stop, exit, quit"]
        attempt_no = 0
        guess = 0
        #so far just sets the number to the random one given on the var
        #might be being silly rn with code not sure how random seed will work when reassigning max and min hopefully wont generate same num
        print("\n NOTE: type stop, quit, or exit to end game early and go back to menu")
        print("\n- - - - - - - - - - -Game Start- - - - - - - - - - -\n")
        while guess != number or attempt_no > attempts_allowed  :
            print(f"Input your guess ")
            guess = input()
            if guess.lower not in exit_lst:
                if type(guess) == int and guess <= max  and guess >= min:
                    attempt_no += 1 
                    if guess < number:
                        print(f"Too low, guess again! \n attempts {attempt_no}")
                    elif guess > number :
                        print(f"Too high, guess again! \n attempts {attempt_no}")
                else:
                    print(f"please put a number between {min} and {max}")
            else:
                break
                


        if guess in exit_lst:
            return "exiting"
        elif guess != number:
            return "you ran out of attempts better luck next time :("
        else:
            return f"{guess} was the number, you got it in {attempt_no} attempts :)"
   
def Game():
    #createsbasic object and runs game
    attempt_num_default = 5
    min_default = 1
    max_default = 100

    game = NumberGuess(attempt_num_default, min_default, max_default)
    game.open_menu()
   
if __name__ == "__main__":

    Game()