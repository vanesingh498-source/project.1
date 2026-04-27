import random

def play():
    while True:
      Computer=random.choice([-1,0,1])
      You=input("enter your choice (s = stone, p = paper, sc = scissors): ").lower()
      Youdict={"s":1,"p":-1,"sc":0}
      reversedict={1:"stone",-1:"paper",0:"scissors"}
      You=Youdict[You]
      print(f"You Choice  {reversedict[You]}\nComputer ChoiCe  {reversedict[Computer]}")
      
      
      if(Computer==You):
            print("It's a draw")
     
      elif(Computer==-1 and You==1):
            print("You Lose!😔")

      elif(Computer==-1 and You==0):
            print("You Win!🏁🎉")      

      elif(Computer==1 and You==-1):
            print("You Win!🏁🎉") 

      elif(Computer==1 and You==0):
            print("You lose!😔")

      elif(Computer==0 and You==-1):
            print("You lose!😔")

      elif(Computer==0 and You==1):
            print("You Win!🏁🎉")      
      else:
           print("Invalid choice ")      
play()      
     