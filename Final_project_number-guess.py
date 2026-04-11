import random
class NumberGuess:
    def __init__(self,min,max):
        self.min = min
        self.max = max
        self.number = random.randint(self.min,self.max)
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
            self.main_game()

    def main_game(self):
        #so far just sets the number to the random one given on the var
        #might be being silly rn with code not sure how random seed will work when reassigning max and min hopefully wont generate same num
        number = self.number
        print("\nthis will be start of game")
        pass

        
    
def Game():
    #createsbasic object and runs game
    game = NumberGuess(1, 100)
    game.open_menu()
   
if __name__ == "__main__":
    #runs game
    Game()