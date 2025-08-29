#This module contains functions for handling text files, formatting them to be used in other functions
#functions:
# - formatgames():reads the game data from 'Game_info.txt' file and returns a list with each element of
#                 the list being another list that represents onle line of the text file (with one gameid
#                 and its info like purchase date, genre ect.)
#
# - formatrent():reads the rental data from 'Rental.txt' file and returns a list with each element of
#                the list being another list that represents onle line of the text file (with one gameid
#                and its rental info like rental date, userid, returndate.)
#
# - formatfeedback():reads the feedback data from 'Game_Feedback.txt' file and returns a list with each element 
#                    of the list being another list that represents onle line of the text file (with one gameid
#                    and its info like rating and user comments)
#
#written by F321713 on 29/11/2023

def formatgames():
    file = open("Game_info.txt") #opens text file 
    lines = file.readlines() #makes each line of a file a string 
    gamestemp=[]#list of all game data from game info text file
    for i in lines:
        i = i.replace('\n', '').split(',')#splits text where , are & removes the \n from the end of each row file 1 is now a list turns into list
        gamestemp.append(i)#appends formatted list to games - each row of file is now a list (e.g lines[0] would be the first line of the file)
    file.close() #closes file
    games=[]
    for i in range(len(gamestemp)):
        if gamestemp[i][0]!='':
            games.append(gamestemp[i])
    return games

def formatrent():
    file = open("Rental.txt")#opens rental info text file
    info = file.readlines()#reads each line of file and turns into string
    rentalinfotemp = [] #list to store data from txt file
    for i in info: 
        i = i.replace("\n",'').split(',')#format info from the txt file into lists
        rentalinfotemp.append(i)
    rentalinfo=[]
    for i in range(len(rentalinfotemp)): #gets rid of any empty lines from the text file (if formatting has had an issue)
        if rentalinfotemp[i][0]!='':
            rentalinfo.append(rentalinfotemp[i])
    return rentalinfo

def formatfeedback():
    file = open("Game_Feedback.txt") #opens text file #file =(file.read()) #reads/runs text file
    lines = file.readlines() #makes each line of a file a element in a string (e.g lines[0] would be the first line of the file)
    commentstemp=[]#list of games - to be filled with info from file 
    for i in lines:
        i = i.replace('\n', '').split(',')#splits text where , are & removes the \n from the end of each row file 1 is now a list turns into lis
        commentstemp.append(i)#appends formatted list to games - each row of file is now a list, all lists in the list games
    file.close() #closes file
    comments=[]
    for i in range(len(commentstemp)):
        if commentstemp[i][0]!='':
            comments.append(commentstemp[i])
    return(comments)

########################################################## TESTS for this file/module
if __name__=='__main__':
    #demonstraing formatgames function
    print('testing formatgames function:')
    games=formatgames()
    print("formatted games: {}".format(games))

    print("\n") #to seperate test
    
    #demonstraing formatrent function
    print('testing formatrent function:')
    rentalinfo=formatrent()
    print("formatted rentals: {}".format(rentalinfo))

    print("\n")
    
    #demonstraing formatfeedback function
    print('testing formatfeedback function:')
    comments=formatfeedback()
    print("formatted feedback: {}".format(comments))