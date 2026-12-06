import random

def game():
    return random.randint(1, 100)
    

def play():
    score = game()
    print(f"Score for this round is : {score}")
    ## read the existing high score 
    with open("hiscore.txt") as f:
        hiscore = f.read()

    if hiscore=="" or int(hiscore) < score:
        if hiscore=="":
            print('No previous high score found. Writing the initial score...')
        else:
            print("New high-score detected. Updating the new score")
        with open("hiscore.txt", 'w') as f:
            f.write(str(score))
    else:
        print("Score is less than current high score so skipping update....")

if __name__ == "__main__":
    play()