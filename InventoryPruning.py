#This module contains functions for pruning/reccommeding gameid's to prune
#functions:
# - pruneusingrating(): formats data from feedback and game info text files, goes though these to see if the game if in the 
#                       game info file, if it is then it looks to see if there is multiple feedback ratings for the same game
#                       if there is then they are merged togeather and avearged to get a list of unique gameid's and their respective
#                       average user rating, the ratings are then sorted with the gameid with the lowest rating selected for pruning
#
# - renttotimeavg(): formats data from game info and rental text values. it checks to see if the gameid's in the rental file are in the 
#                    game info file, if they are then it looks though the rental file and uses datetime to work out the legnth of each
#                    rental. using this information it then merges the rental times togeather for the times where a game has been rented
#                    multiple times, resulting in a list of gameid's and the amound of days they have been rented. then it looks though the 
#                    game info text file and works out how many days the game has been in the database for and then uses this to work out
#                    the percentage of days the game has been rented out compared to how long it has been owned for. these percentages
#                    are then sorted with the gameid with the lowest percentage selected for pruning
#
# - prunegames(recprune): takes the gameid that has been reccommeded for pruning and removes it from the list of data from the gameinfo
#                         text file before rewriting the data to the text file 
#
#written by F321713 on 05/12/2023

import database as db
from datetime import datetime

def pruneusingrating():
    comments=db.formatfeedback()#gathers info from feedback text file
    games = db.formatgames()#gethers info from gameinfo text file
    del(comments[0]) 
    for i in range(len(comments)):
        del(comments[i][2]) #gets rid of the worded feedback part of the feedback text file
    inventory=[]
    for i in range(0,len(comments)):
        average=1 #sets the average counter at one
        for j in range(0,len(comments)):
            if i == j: #checks though the list to see if any of the gameid's are the same in different lines, meaning they would have to be merged
                merge = False #if there the same line then dont merge 
            else:
                if (comments[i][0]) == (comments[j][0]): #if there are multiple feedbacks for the same game id
                    merge = True
                    average=average+1 #adds to the average
                    comments[i][1] = ([(int(comments[i][1][0])+int(comments[j][1][0])),average]) #makes the scores its a list of [score total, average]
                    comments[j][0] = '' #replaces of of the lines with an empty value to signify its merged
    ################## checking to see if already pruned by checking in game info and gets rid of merges
    for i in range(len(comments)):
        for k in range(len(games)): #checks through the comments and gameinfo files to see if the gameid is in the game info file, otherwise it cant be pruned as it already has
            if comments[i][0] == games[k][0]:
                inventory.append(comments[i]) #if its in the game info file add to the list 
    ##################################
    for i in range(len(inventory)):
        if type(inventory[i][1]) == list: #checks though to see if the inverntoy file has any [score total,average] and then works out this value
            inventory[i][1] = int(inventory[i][1][0])/int(inventory[i][1][1])       
    names=[]
    rating=[]
    for i in range(len(inventory)):
        names.append(inventory[i][0]) #splits the invertory list into names and rating so it can be plotted onto a graph later
        rating.append(float(inventory[i][1]))
    pruneid=sorted(rating) #sorts the average ratings
    recprune=''
    for i in range(len(rating)):
        if pruneid[0] == rating[i]:
            recprune=recprune+names[i]+','
    return(names,rating,recprune) #uses the sorted list to create a string of the lowest rated gameid's to reccommed to be pruned


def renttotimeavg():
    today = datetime.today().strftime('%Y-%m-%d') #gets todays date in a string using datetime
    rentalinfo = db.formatrent() #gets info from rental text file
    del(rentalinfo[0])
    for i in range(len(rentalinfo)):
        rentalinfo[i][0]=rentalinfo[i][0].lower() #makes all the gameid's in lowercase to make sure nothing missed
    #####################
    games = db.formatgames() #gets info from gameinfo text file
    #####################
    for i in range(len(rentalinfo)): 
        del(rentalinfo[i][3]) #goes though the rental text file and removes the userids that rented them
        if (rentalinfo[i][2]) == ' ': 
            rentalinfo[i][2] = '{}/{}/{}'.format(today[-2:],today[5:7],today[:4])#changes all non returned games to todays date to find the current amount of day its been rented for in total
    for i in range(len(rentalinfo)):
        delta = str(datetime(int((rentalinfo[i][2])[-4:]),int((rentalinfo[i][2])[3:5]),int((rentalinfo[i][2])[:2]))-datetime(int((rentalinfo[i][1])[-4:]),int((rentalinfo[i][1])[3:5]),int((rentalinfo[i][1])[:2])))
        if delta == '0:00:00': #for all gameid's in rental it works out how many days they've been rented from - if 00.00.00 means the same day, so I treat it as if its been rented for one day
            rentalinfo[i][1] = 1
        else:
            count=0
            for j in delta:
                if j == ' ': #this loop just formats the date time 
                    break
                else:
                    count=count+1
            rentalinfo[i][1] = int(delta[:count]) #adds the amount of days its been rented for instead of the date it was rented from 
    #####################
    for i in range(len(rentalinfo)):
        del(rentalinfo[i][2]) #deletes the part of the lists that represents when it was returned - serves no purpose any more
    #####################
    averagerent=[]
    for i in range(0,len(rentalinfo)):
        for j in range(0,len(rentalinfo)):
            if i == j:  #checks though the list to see if any of the gameid's are the same in different lines, meaning they would have to be merged
                merge = False  #if there the same line then dont merge
            else:
                if (rentalinfo[i][0].lower()) == (rentalinfo[j][0].lower()): #if there are multiple feedbacks for the same game id
                    merge = True 
                    rentalinfo[i][1] = (rentalinfo[i][1])+(rentalinfo[j][1]) #adds the two amount of days rented togeather to get total amount of days rented for that gameid
                    rentalinfo[j][0] = '' #replaces of of the lines with an empty value to signify its merged
    ################## checking to see if already pruned by checking in game info and gets rid of merges
    for i in range(len(rentalinfo)):
        for k in range(len(games)):
            if rentalinfo[i][0] == games[k][0]: #checks through the comments and gameinfo files to see if the gameid is in the game info file, otherwise it cant be pruned as it already has
                averagerent.append(rentalinfo[i])
    ####################
    for i in range(len(averagerent)):
        for j in range(len(games)):
            if averagerent[i][0] == games[j][0]: #goes though all values of the average rent list and finds the date when the corresponding gameid was added to database 
                buydate=str((datetime(int(today[0:4]),int(today[5:7]),int(today[-2:]))-(datetime(int((games[j][5])[-4:]),int((games[j][5])[3:5]),int((games[j][5])[:2])))))
                count=0 #gathers buydate and works out the time between the buydate and now to find how many days its been in database
                for k in buydate:
                    if k == ' ':
                        break  #loop just formats that buydate
                    else:
                        count=count+1
                averagerent[i][1]=(int(averagerent[i][1]))/(int(buydate[:count]))*100 #for each gameid it then works out the percentage of days its been rented compared to days since added to database
    ###################
    ids=[]
    percent=[]
    for i in range(len(averagerent)):
        ids.append(averagerent[i][0]) #splits the invertory list into names and rating so it can be plotted onto a graph later
        percent.append(averagerent[i][1])
    pruneid=sorted(percent) #sorts percentage values to get the lowest
    recprune=''
    for i in range(len(percent)):
        if pruneid[0] == percent[i]:
            recprune=ids[i]+',' #makes a string of gameid's with the lowest percentage of rented time 
    return(ids,percent,recprune)

def prunegames(recprune):#function takes the string of reccommended gameid's to prune
    games = db.formatgames()
    toprune = recprune.split(',') #formats the string into a list of gameid's to prune
    for i in toprune:    
        for j in range(len(games)):
            if i.upper() == games[j][0].upper(): #looks though game info file and when it finds the gameid it changes it to blank, symbolising pruned 
                games[j]=['','']
    prunedgames=[]
    for i in range(len(games)):
        if (games[i][0]) != '': #only appends non pruned froms to text file
            prunedgames.append(games[i])
    editgameinfo = open("Game_info.txt","w")#opens text file so it can be written to
    for i in range(len(prunedgames)):
        editgameinfo.write('{},{},{},{},{},{}\n'.format(prunedgames[i][0],prunedgames[i][1],prunedgames[i][2],prunedgames[i][3],prunedgames[i][4],prunedgames[i][5]))
    print('{}  successfully pruned'.format(recprune)) #writes only the non pruned rows back to the text file

########################################################## TESTS for this file/module
if __name__=='__main__':
    #demonstraing pruneusingrating function
    print('testing pruneusingrating function: \n')
    names,rating,recprune=pruneusingrating()
    print("pruneusingrating:\ngameid's = {}\nratings = {}\nreccommended for pruning = {}".format(names,rating, recprune))

    #demonstraing renttotimeavg function
    print('testing renttotimeavg function: \n')
    ids,percent,recprune=renttotimeavg()
    print("renttotimeavg:\ngameid's = {}\npercent of time rented = {}\nreccommended for pruning = {}".format(ids,percent, recprune))