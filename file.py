#my architecture for a hash function is to first instantiate the 
#storage, then to create a second storage to copy the unsorted quotes
#into, then a function for each titles and quotes, that returns BOTH
#the collision amount, and time taken.

#this time the hash function was improved further by making it so the index that every value is matters, so 'meat' and 'team' don't give the same output


#Title table:
#Collisions: 1329800
#Unused Spaces: 0
#Time Taken: 0.12165951728820801

#Quote table:
#Collisions: 1273300
#Unused Spaces: 0
#Time Taken: 0.15027427673339844

#ord function was looked up.


import csv
import time


#CREATE MOVIE FUNCTION
def createMovie(title,genre,release,director,revenue,rating,duration,producer,quote):
    movie = {
        "title":title,
        "genre":genre,
        "release":release,
        "director":director,
        "revenue":revenue,
        "rating":rating,
        "duration":duration,
        "producer":producer,
        "quote":quote
    }
    return movie

#LOAD MOVIES FUNCTION - reads the movie file and puts it into a movies array
def loadMovies(filename):
    movies = []
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)                  # skip the header row
        for row in reader:
            if len(row) != 9:         # skip blank or malformed lines
                continue
            movies.append(createMovie(*[field.strip() for field in row]))
    return movies

#FINDS AN OPEN INDEX - returns an index to put the movie. if can't find an open one, returns None
def findOpenIndex(initialIndex,storage):
    storageLength = len(storage)
    for i in range(initialIndex,storageLength):
        if storage[i] == None:
            return i
    for i in range(0,initialIndex):
        if storage[i] == None:
            return i
    return None
    

#kinda just puts everything together
def insertViaTitle(storage,input):
    hashKey = buildHash(input["title"])
    index = indexifyKey(hashKey,len(storage))
    validIndex = findOpenIndex(index,storage)
    if validIndex == None:
        return None
    storage[validIndex] = input
    return (validIndex - index) % len(storage)

def insertViaQuote(storage,input):
    hashKey = buildHash(input["quote"])
    index = indexifyKey(hashKey,len(storage))
    validIndex = findOpenIndex(index,storage)
    if validIndex == None:
        return None
    storage[validIndex] = input
    return (validIndex - index) % len(storage)



# Made the index of the character matter so that 'team' and 'meat' don't give the same key.

def buildHash(input):
    key = 1
    i = 1
    for ch in input:
        key += ord(ch)*i*50
        i+=1
    return key


 
#makes an index to check first in the array. takes a hash & the size of the storing array and returns an index
def indexifyKey(hash,size):
    return hash % size


# function to find not used indices
def findEmpties(array):
    empties = 0
    for index in array:
        if index == None:
            empties += 1
    return empties





#START HERE

print("starting sort")

#make storage
storageSize = 15000
storageArray = [None] * storageSize

#make quote storage
quoteStorageArray = [None] * storageSize

movies = loadMovies("MOCK_DATA.csv")

def buildTitleTable(movies, storage):
    collisions = 0
    start = time.time()
    for movie in movies:
        steps = insertViaTitle(storage, movie)
        if steps is None:
            print("title table full")
            break
        collisions += steps
    return collisions, time.time() - start

def buildQuoteTable(movies, storage):
    collisions = 0
    start = time.time()
    for movie in movies:
        steps = insertViaQuote(storage, movie)
        if steps is None:
            print("quote table full")
            break
        collisions += steps
    return collisions, time.time() - start

titleCollisions, titleTime = buildTitleTable(movies, storageArray)
quoteCollisions, quoteTime = buildQuoteTable(movies, quoteStorageArray)

print("Hash Function #4 - index matters")
print("Title table:")
print("Collisions:", titleCollisions)
print("Unused Spaces:", findEmpties(storageArray))
print("Time Taken:", titleTime)
print()
print("Hash Function #4 - index matters")
print("Quote table:")
print("Collisions:", quoteCollisions)
print("Unused Spaces:", findEmpties(quoteStorageArray))
print("Time Taken:", quoteTime)
