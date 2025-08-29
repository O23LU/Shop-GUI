#this module contains funtions that check if a game can be returned and return it based on the rental text file
#functions:
# - returnrentedgames(gameid,returndate): takes a gameid and the date that it is being returned on and changes the empty 
#                                         return date element with the current date then rewrites this information to the 
#                                         rental text file, to indicate its been returned
#
# - gamereturn(gamereturn): takes the gameid of the game you want to return and checks to see if there is any line in the rental
#                           text file that contains this gameid and an empty element in the return date part of the file to tell the 
#                           user wether or not the game can be returned
#
#written by F321713 on 01/12/2023
import database as db

def returnrentedgames(gameid,returndate):#function takes a sumbited game id and return date 
    rentalinfo = db.formatrent() #gathers info from rental text file
    for i in range(len(rentalinfo)):
        if rentalinfo[i][0].upper() == gameid.upper(): #checks though each line of the text file to see if the gameid's match
            if rentalinfo[i][2]==' ': #if the game id's match and there is no return date - has found the correct line
                rentalinfo[i][2]=returndate #replaces the empty return date with the return date(which is today)
    file=open('Rental.txt','w') #opens the text file in write 
    for i in range(len(rentalinfo)): #goes though all lines of the altered rentals file
        file.write('{},{},{},{}\n'.format(rentalinfo[i][0],rentalinfo[i][1],rentalinfo[i][2],rentalinfo[i][3])) #appends the rows, forming the updated rental file
    print('Game returned successfully')


def gamereturn(gamereturn): #function that takes the gameid the user wants to return 
    rentalinfo=db.formatrent() #gathers rental info 
    for i in range(1,len(rentalinfo)): #loops to look through all mini lists(info for each game)
        if (gamereturn).upper() == (rentalinfo[i][0]).upper():  #if the user gameid is the same as any of the lines in the rental info text file
            if rentalinfo[i][2] == ' ': #if the return date is empty it means it can be returned
                print("This game can be returned ")
                print("")
                canreturn=True
                return canreturn
            else:
                canreturn=False
        else:
            canreturn=False
    print("This game can't be returned ")
    return canreturn

########################################################## TESTS for this file/module
if __name__=='__main__':
    #demonstraing pruneusingrating function
    print('testing gamereturn function: (using gameid = cod03) \n')#expected to be able to return
    canreturn=gamereturn('cod03')
    print("pruneusingrating: {}".format(canreturn))