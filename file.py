#my architecture for a hash function is to first instantiate the 
#storage, then to create a second storage to copy the unsorted quotes
#into, then a function for each titles and quotes, that returns BOTH
#the collision amount, and time taken.

#this is the linked version. Other than that, the hash function used is the original one.

#Title table:
#Collisions: 1135183
#Unused Spaces: 4900
#Time Taken: 0.07610249519348145


#Quote table:
#Collisions: 1123518
#Unused Spaces: 4900
#Time Taken: 0.0941157341003418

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

#LOAD MOVIES FUNCTION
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


#LINKED LIST NODE
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None




def buildHash(input):
    key = 1
    for ch in input:
        key += ord(ch) * 50
    return key


#makes an index to check first in the array. takes a hash & the size of the storing array and returns an index
def indexifyKey(hash,size):
    return hash % size


#puts everything together. returns the number of nodes already in the chain
#(the "collisions" for this insert)
def insertViaTitle(storage,input):
    hashKey = buildHash(input["title"])
    index = indexifyKey(hashKey,len(storage))

    newNode = Node(input)

    # if the index is empty just make the new node the head
    if storage[index] is None:
        storage[index] = newNode
        return 0

    # otherwise find the end of the linked list and add it there
    collisions = 1
    current = storage[index]
    while current.next is not None:
        current = current.next
        collisions += 1
    current.next = newNode
    #return the collision
    return collisions


def insertViaQuote(storage,input):
    hashKey = buildHash(input["quote"])
    index = indexifyKey(hashKey,len(storage))

    newNode = Node(input)

    # if the index is empty just make the new node the head
    if storage[index] is None:
        storage[index] = newNode
        return 0

    # otherwise find the end of the linked list and add it there
    collisions = 1
    current = storage[index]
    while current.next is not None:
        current = current.next
        collisions += 1
    current.next = newNode
    #return the collision
    return collisions


#lookup by title, walks the chain at the hashed index
def findMovie(storage,title):
    index = indexifyKey(buildHash(title),len(storage))
    current = storage[index]
    while current is not None:
        if current.data["title"] == title:
            return current.data
        current = current.next
    return None


def findEmpties(array):
    empties = 0
    for bucket in array:
        if bucket is None:
            empties += 1
    return empties


#START HERE

print("starting sort")

#make storage
storageSize = 5000
storageArray = [None] * storageSize

#make quote storage
quoteStorageArray = [None] * storageSize

movies = loadMovies("MOCK_DATA.csv")

def buildTitleTable(movies, storage):
    collisions = 0
    start = time.time()
    for movie in movies:
        collisions += insertViaTitle(storage, movie)
    return collisions, time.time() - start

def buildQuoteTable(movies, storage):
    collisions = 0
    start = time.time()
    for movie in movies:
        collisions += insertViaQuote(storage, movie)
    return collisions, time.time() - start

titleCollisions, titleTime = buildTitleTable(movies, storageArray)
quoteCollisions, quoteTime = buildQuoteTable(movies, quoteStorageArray)

print("")
print("Hash function #5 - Linked version")
print("Title table:")
print("Collisions:", titleCollisions)
print("Unused Spaces:", findEmpties(storageArray))
print("Time Taken:", titleTime)
print()
print("Hash function #5 - Linked version")
print("Quote table:")
print("Collisions:", quoteCollisions)
print("Unused Spaces:", findEmpties(quoteStorageArray))
print("Time Taken:", quoteTime)