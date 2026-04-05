import json

class Music:
    def __init__(self, value):
        self.value = value
        self.next = None

class Playlist:
    def __init__(self, song):
        new_song = Music(song)
        self.head = new_song
        self.tail = new_song
        self.length = 1




#==========================================================
#===================  Print Method  =======================
#==========================================================



    #This method will be to print the current user's album:
    def print_album(self):
        print("\n+--------------------------+")
        print("|      Favorite Songs      |")
        print("+--------------------------+")

        temp = self.head
        x = 1

        if temp is None:
            print("| No favorite songs yet.   |")

        else:
            while temp is not None:
                line = f"{x}. {temp.value}"
                print(f"| {line:<25}|")
                temp = temp.next
                x += 1

        print("+--------------------------+\n")








#==========================================================
#===================  Addition Methods  ====================
#==========================================================



    #This method here is to add songs to the album:
    def add_song(self, value):
        new_song = Music(value)

        #If there are no current songs, the newest song will become the head and tail of the LL:
        if self.head is None:
            self.head = new_song
            self.tail = new_song

        #Otherwise, the song will be added to the LL:
        else:
            self.tail.next = new_song
            self.tail = new_song
        
        self.length += 1
        return True
    
    #This method is to add a song directly to top 1:
    def prepend_song(self, value):
        new_song = Music(value)

        #If there are no current songs, the newest song will become the head and tail of the LL:
        if self.head is None:
            self.head = new_song
            self.tail = new_song

        #Otherwise, the new song will be added as the first song in the album:
        else:
            new_song.next = self.head
            self.head = new_song

        self.length += 1
        return True
    
    #This get_song method will help the "insert_song", the user doesn't need to use this method:
    def get_node(self, index):
        if index < 0 or index >= self.length:
            return None

        else:
            temp = self.head
            for _ in range(index):
                temp = temp.next
            return temp
                    
    #This method will run if the user wants to change a specific song for a different one:
    def insert_song(self, index, value):

        #If the index input is less than 0 or greater than the LL length, it will return None:
        if index < 0 or index >= self.length:
            return None
        
        #If index input is equal to 0, it will return the method "prepend_song":
        if index == 0:
            return self.prepend_song(value)
        
        #If index input is equal to the LL length, it will return the method "add_song":
        if index == self.length:
            return self.add_song(value)
        
        #If none of the above are true, then we will add a new song to the album in a specific index the user wants:
        else:
            new_song = Music(value)
            temp = self.get_node(index - 1)
            new_song.next = temp.next
            temp.next = new_song
            self.length += 1
            return True
        






#==========================================================
#===================  Removal Methods  ====================
#==========================================================



    #This method here will pop the last song added to the album:
    def pop_song(self):
        if self.length == 0:
            return None
        
        temp = self.head
        pre = self.head

        while (temp.next):
            pre = temp
            temp = temp.next

        self.tail = pre
        self.tail.next = None
        self.length -= 1

        if self.length == 0:
            self.head = None
            self.tail = None
        return temp


    
    #This method will remove the first song from the album:
    def pop_first_song(self):
        if self.length == 0:
            return None
        
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1
        
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
    

    def remove_song(self, index):
        #If the index input is less than 0 or greater than the LL length, it will return None:
        if index < 0 or index >= self.length:
            return None
        
        #If index input is equal to 0, it will return the method "pop_first_song":
        if index == 0:
            return self.pop_first_song()
        
        #If index input is equal to the LL length, it will return the method "pop_song":
        if index == self.length:
            return self.pop_song()
        
        else:
            prev = self.get_node(index - 1)
            temp = prev.next
            prev.next = temp.next
            temp.next = None
            self.length -= 1
            return temp
        



        


#==========================================================
#==========================================================
#==========================================================



new = Playlist("Song 1")

new.add_song("Song 2")
new.add_song("Song 3")
new.add_song("Song 4")
new.add_song("Song 5")




new.print_album()

