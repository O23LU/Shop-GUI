#This module contains functions for adding and searching games using the 'Game_info.txt'
#functions:
# - addgame(gdata):takes in a string of 6 elements, each representing one of the six pieces of information
#             needed to add to the 'Game_info.txt' it then checks to see is the game id is already in use
#             if it isnt in use it will add a line to the bottom of the file with the new information
#
# - addgamedata(gdata,category,input):takes in the same string of 6 elements thats in the addgame() function along with a category
#                 and a user input, it will then find what index in the list the categoy represents and replace
#                 that element in the list with the user input 
#
# - gamesearch(search,category):takes a category and search and finds what index the category represents and then checks each line
#                of the 'Game_info.txt' to see if the search is equal to the value for that line, if it is it will add
#                all these lines of the 'Game_info.txt' to a list to be displayed 
#
#written by F321713 on 01/12/2023

import database as db
import GameRent as rc

def addgame(gdata):#function that adds a game to the database(text file in this case)
    games = db.formatgames() #gathers info from gameinfo text file
    indbcheck=0
    for i in range(1,len(games)):
        if gdata[0].upper() == games[i][0].upper(): #checks to see if this gameid is in gameinfo.txt
            indbcheck = 1
            break
    if indbcheck == 1:
        print('Cannot add to database as a game with this Game ID already exists') #if gameid already in gameinfo.txt then cant be added again
    else:
        editfile = open("Game_info.txt","a")#opens text file so it can be written to
        editfile.write("{},{},{},{},{},{}\n".format(gdata[0],gdata[1],gdata[2],gdata[3],gdata[4],gdata[5])) #writes to file \n incriments by one 
        editfile.close()#closes file
        print('Game added to database') #adds to database if gameid not already in use


def addgamedata(gdata,category,input):#function that adds a game to the database(text file in this case)
    games = db.formatgames()#gathers data from gameinfo text file
    for indx, i in enumerate(games[0]):
        if i == category: #looks by catagory and adds to  that categorys index in the list
            indexed = indx
            gdata[indx]=input
            return (gdata)


def gamesearch(search,category): #function that searches for a title
    games = db.formatgames()#gathers data from gameinfo text file
    searchcount=0
    indexed=0
    found=[]
    for indx, i in enumerate(games[0]):#looks by catagory and looks at that categorys index in the list
        if i == category:
            indexed = indx
    for k in range(len(games)):
        if ((games[k][indexed]).upper()) == search.upper(): #looks through the game list 
            searchcount=searchcount+1 #for every title we have added one to count
            found.append(games[k])
    if searchcount > 0:
        for i in range(len(found)):
            canrent = rc.rentalcheck(found[i][0]) #tells user if the game can be rented 
            if canrent == True:
                found[i].append('Can be rented')
            else:
                found[i].append('Cannot be rented')
        return found
    else:
        print ("nothing found in database, sorry")#tells user if there is nothing in the database with that information

########################################################## TESTS for this file/module
if __name__=='__main__':
    #these functions rely on ones from the database.py - test for them are at the bottom of that python file
    #demonstraing gamesearch function
    print('testing gamesearch function: (searching for game id = cod01)')
    print("gamesearch: {}".format(gamesearch('cod01','GameID')))

    print("\n")
    
    #demonstrating addgamedata function
    gdata=['','','','','',''] #just to give it an instance of gdata
    print("testing addgamedata function:\n(adding gameid = test01, platform = playstation, genre = action, title = test, publisher = ea)")
    gdata = addgamedata(gdata,'GameID','test01')
    gdata = addgamedata(gdata,'Platform','playstation')
    gdata = addgamedata(gdata,'Genre','action')
    gdata = addgamedata(gdata,'Title','test')
    gdata = addgamedata(gdata,'Publisher','ea')
    print("addgamedata list: {}".format(gdata))

    