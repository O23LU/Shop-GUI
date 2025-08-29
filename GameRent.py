#This module contains functions for checking, finding using 'Rental.txt' and 'Game_info.txt'
#functions:
# - rentalcheck(rentgameid):takes a gameid and looks to see if its in 'Game_info.txt', if it is it will then check 
#                           to see if it is currently being rented by looking to see if there is a return date 
#                           on the line of the 'Rental.txt' that has that gameid
#
# - finduserrentedgames(userid):takes in a userid and checks to see if it appears in any line of the 'Rental.txt'
#                               if it does it then looks to see if the rentals linked to this userid have a return date
#                               if not that indicates they are currently renting it and adds it to the rentedgames list
#
# - rentgame(gameid,today,id):takes in a gameid, todays date and a userid and formats them in the same way as the lines
#                             in the 'Rental.txt' are. it then keeps the return date empty to signify that it is currently 
#                             being rented and adds this new line to 'Rental.txt'
#
#written by F321713 on 03/12/2023

import database as db

def rentalcheck(rentgameid):#takes the id of the game you want to rent
    rentalinfo = db.formatrent()#gets the info from rental and game info text files (will be used to check user inputs and gather info from)
    gameinfo = db.formatgames()
    rentdate=[] #list to store data of when last rented
    for i in range(1,len(gameinfo)):
        if (rentgameid.upper())==(gameinfo[i][0].upper()):#checks if the gameid you want to rent is in the gameinfo database
            rented=1 #if its in the gameinfo file sets it to being avaliable to rent by default
            for i in range(len(rentalinfo)):
                if rentgameid.upper() == ((rentalinfo[i][0]).upper()): #checks to see if the game id is in the rental txt file
                    if (rentalinfo[i][2]) == ' ':#indicates in the rental text file that its rented
                        print ("{} is currently rented (as of {}) so cannot be rented - sorry ".format(rentgameid,(rentalinfo[i][1]))) #tells user
                        canrent=False #this returned value can then be used indicate that its being rented already
                        return canrent
                    else:
                        rented=1 #if its in the rental file but has a return date that indicatates it is avaliable to rent again
            break
        else:
            rented=0 #if the game is not in the game info file then it cant be rented 
    if rented==1:
        print("{} can be rented".format(rentgameid)) #tells user that it can be rented 
        canrent=True#this returned value can then be used indicate that it can be rented 
        return canrent
    elif rented == 0:
        print('{} is not in the database, try another Game ID'.format(rentgameid)) #tells user they gave a invalid game id
        canrent=False#this returned value can then be used indicate that its being rented already
        return canrent    

def finduserrentedgames(userid): #takes the userid to find what games they have rented
    rentedgames=[] #list for the games rented by the userid to go in
    rentalinfo = db.formatrent() #gathers rental info from text file
    for i in range(len(rentalinfo)):
        if (rentalinfo[i][3].upper()) == (userid.upper()): #checks through all the lines in the text file to see if the userid matches 
            if rentalinfo[i][2] == ' ': #if the userid matches and there is no returndate that indicates its currently being rented by that user 
                rentedgames.append(rentalinfo[i]) #adds this rental info to the rented games list
    return rentedgames

def rentgame(gameid,today,id):#function that adds a game to the database(text file in this case)
    editfile = open("Rental.txt","a")#opens text file so it can be written to
    editfile.write("{},{}, ,{}\n".format(gameid,today,id)) #writes to file \n incriments by one 
    editfile.close()#closes file
    print('Game rented successfully')

########################################################## TESTS for this file/module
if __name__=='__main__':
    #demonstraing rentalcheck function
    print('testing rentalcheck function: (using gameid = mine01)') #expected to not be avaliable
    canrent=rentalcheck('mine01')
    print("rentalcheck for 'mine01': {}".format(canrent))

    print("\n")
    #demonstrating finduserrentedgames function
    print ("testing finduserrentedgames function: (using userid = oshh)") #expected to be a list of 2 games
    rentedgames = finduserrentedgames('oshh')
    print ("finduserrentedgames for 'oshh': {}".format(rentedgames))