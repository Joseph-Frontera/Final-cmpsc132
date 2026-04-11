import random
class NumberGuess:
    def __init__(self,min,max):
        self.min = min
        self.max = max
        self.number = random.randint(self.min,self.max)
    def open_menu(self):
    
        print(f"Hello! What whould you like to do today \n Type option you want to do \nPlay\nSettings\nRecords\nHelp\n")
    
    

        
        



def Game():
    game = NumberGuess
   
if __name__ == "__main__":
    print("hello world")
    Game()