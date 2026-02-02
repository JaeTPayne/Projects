import random


#-dev notes & labels here-#
#-assignment: cleanup, who played the highest game? (2 player)
#-table nest array: limit to 1 card played for now
def ndeck(shuffle):
    spades = '\u2660'
    hearts = '\u2665'
    diamonds = '\u2666'
    clubs = '\u2663'
    suits = [spades, hearts, diamonds, clubs]
    faces = ['A', 'J', 'Q', 'K']
    deck = []
    for s in suits:
        for x in range (2,11):
            deck.append('%d%s' %((x,s)))
        for f in faces:
            deck.append(f+s)
    if shuffle:
        random.shuffle(deck)
    
    return deck
    
    
#-default mode=0 is draw (count)# of cards, mode=1: draw until count is achieved-#    
def draw(drawfr,drawto,count=1,mode=0):     
    for i in range (count):
        if mode == 1 and count == len(drawto):
            return
        drawto.append(drawfr.pop(0))

'''
test code
'''
def comp(cards):
    comparray = []
    faces = ['A', 'J', 'Q', 'K']
    for c in range(0,len(cards)):
        x = cards[c][:-1]
        if x in faces: 
            match x:
                case "J":
                    x = 10    
                case "Q":
                    x = 10
                case "K":
                    x = 10    
                case "A":    
                    x = 11
        else:
            x = int(x)
        comparray.append(x)
    high_int = (max(comparray))

    
    #functionguts:
    print("devnotes:")
    print("showing compaired values",comparray)
    print("highest value is index",comparray.index(high_int))
    return comparray.index(int(high_int))
    

def get_sum(cards):
    array_int = []
    faces = ['A', 'J', 'Q', 'K']
    for c in range(0,len(cards)):
        x = cards[c][:-1]
        if x in faces: 
            match x:
                case "J":
                    x = 10    
                case "Q":
                    x = 10
                case "K":
                    x = 10    
                case "A":    
                    x = 11
        else:
            x = int(x)
        array_int.append(x)
    array_total = sum(array_int)
    return array_total

    
    #functionguts:
    print("devnotes:")
    print("showing array sum",array_total)       
            
    

'''
def comp(c1,c2):    
    faces = ['A', 'J', 'Q', 'K']
    x = c1[:-1]
    y = c2[:-1]
    if x in faces:
        match x:
            case "J":
                x = 11    
            case "Q":
                x = 12
            case "K":
                x = 13    
            case "A":    
                x = 14
    else:
        x = int(x)
        
    if y in faces:
        match y:
            case "J":
                y = 11    
            case "Q":
                y = 12
            case "K":
                y = 13    
            case "A":    
                y = 14
    else:
        y = int(y)
    
    if x > y:
        print("x > y")
        return 1        
    else:
        print("x < y")
        return 0
'''    
