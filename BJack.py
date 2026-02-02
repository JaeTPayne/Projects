import Cards


sdeck = []
hands = []
playedcards = []
player_scores = []



#-Game Opening-#
print("Running BlackJack...")

#-Add Players-#
print("\nHow many players?")
while True:    
    try:
        addplayers = int(input())+1
        if addplayers > 1:
            break
        else:
            print("Please input # higher than 1")
    except ValueError:
        print("Please input a NUMBER")
table = [None]*int(addplayers)        
for i in range (int(addplayers)):
    hands.append([])
    player_scores.append(0)


#-Deck Shuffle(Cards.py)-#    
print("\nShuffling Deck")
newdeck = Cards.ndeck(True)

#-Dealing Cards-#
handsize = 2
for h in range (handsize):
    for i in range (int(addplayers)):
        hands[i].append(newdeck.pop(0))
print("\nDealing player hands...")




#-Gameplay Loop-#
com = ["help","table","stand","hit","test","score"]
player_id = 0
round_count = 0

while True:
    print("player_id is currently:",player_id)
    if round_count == 1 & player_id == addplayers:
        print("\nFinal round is finished!")    
        if Cards.get_sum(hands[-1]) > 21:
            print("\nplayers win!")
            print("Play again? [y/n]")
            playagain = input()
            if playagain == "y":
               print("restart here")
            else:
                print("Thanks for playing!")
                print("goodbye")
                end()
        else:
            print("Count scores, determine winner!")

    if player_id == addplayers:    
        print("\nRound is finished!")    
        if Cards.get_sum(hands[-1]) > 21:
            print("\nplayers win!")
            print("Play again? [y/n]")
            playagain = input()
            if playagain == "y":
               print("restart here")
            else:
                print("Thanks for playing!")
                print("goodbye")
                quit()  
        else:
            print("Players final turn")
            player_id = 0 
            round_count = 1
    
        #-(Skip busted players)-#

    if Cards.get_sum(hands[player_id]) > 21:
                print("\n")
                player_id +=1

    if player_id == addplayers-1: 
        print("\nDealer's turn")
        print (hands[player_id])
    else:      
        print ("\nPlayer",player_id+1,"'s turn")
        print (hands[player_id])

    play = input()
    if play in com:
        match play:   
            case "stand":
                if player_id == addplayers-1: 
                    print("\nDealer stands")
                else:      
                    print("Player",player_id+1,"stands")
                    print (hands[player_id])
                player_id +=1
            case "hit":
                Cards.draw(newdeck,hands[0+player_id],1,0)
                print (hands[player_id])
                Cards.get_sum(hands[player_id])
                if Cards.get_sum(hands[player_id]) > 21:
                    if player_id == addplayers-1: 
                        print("\nDealer busts!")
                        print (hands[player_id])
                        player_id +=1
                    else:      
                        print("\nPlayer",player_id+1,"busts")
                        print (hands[player_id])
                        player_id +=1
            case "test":
                print("test worked!")
                
            case "help":
                print()
                print("[hit]Draw 1 card (at the risk of going over 21).")
                print("[stand]Finish your turn without making a move.")
                print("[table]Show card recently played on the table.")
                print("[score]Show current score.")
                print()
                
            case "table":
                print("Last cards played")
                print(table)
                
            case "score":
                print("Here's the score",player_scores)
                
            case _:
                print()
                print("Enter help for commands!")
        





'''
set blackjack limit
score limits
# of rounds
DEFAULT SETTING

        Rules of blackjack:
        Finish game with highest total w/o going over 21 "busting"
        Blackjack is played with up to 7 people 
            against the dealer
        Face cards = 10 points
        Dealer draws 2 cards
        Players are dealt 2 cards
        Ace can be treated as 1 or 11
        Hit:Draw card (player can draw as much as they want
        but if they surpass 21 they bust)
        Stand:Pass
        Once all players Stand or Pass,
            dealer plays one more time (can Hit or Stand)
        If Dealer Busts, Players [who didn't bust] win. If dealer stands,
            player scores are compaired to dealer hand. If players [who didn't bust]
            are closer to dealer, they win.
        A perfect hand is called a "BlackJack" consisting of a an ace and to 10's
        or face cards.
        
            


start play loop
    what happens during play loop
        moves:
            draw (deal to me)
            pass
            (auto) show table
    score check:
        Ace checker: if ace is in hand check:
            If under 21, ace = 11
            if over 21 w/ ace, remove 10 points(rendering ace = 1)

        closest to 21 wins
        add win to score
        add round# to round limit
continue until score OR round limit reached
declare winner
game end or play again?
'''
    