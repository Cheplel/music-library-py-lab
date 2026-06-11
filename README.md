# Lab: Inheritance, Class Attributes, and Class Methods- Music Library System


### Task 1: Define the Problem

Build a song class. As a user, one should be able to:
* Build a song object
* See information about all songs
* Use methods that will add to the songs

### Task 2: Determine the Design

* Song
  * Attributes
    * name
    * artist
    * genre
  * Class Attributes
    *  count
    *  genres
    *  artists
    *  genre_count
    *  artists_count
  * Class Methods
    * add_song_to_count
    * add_to _genres
    * add_to_artists
    * add_to_genre_count
    * add_to_artists_count

### Task 3: Develop, Test, and Refine the Code


#### Step 1: Create song class

* ```__init__```:
  * name
  * artist
  * genre
* Class Attributes:
  * We need our Song class to be able to keep track of the number of songs that it creates
  * We need our Song class to be able to show us all of the artists of existing songs
  * We need our Song class to be able to show us all of the genres of existing songs
  * We also need our Song class to be able to keep track of the number of songs of each genre it creates
  * Ex:
    * {"Rap": 5, "Rock": 1, "Country": 3}
  * Lastly, we want our Song class to reveal to us the number of songs each artist is responsible for
  * Ex:
    * {"Beyonce": 17, "Jay-Z": 40}
  * count
  * genres
  * artists
  * genre_count
  * artists_count

#### Step 2: Class methods

* Each of the class methods should trigger upon the new song being created.
* add_song_to_count
  * Increments the value of count by one
* add_to _genres
  * Adds any new genres to a class attribute genres
  * Ensure there are only unique genres - no duplicates!
* add_to_artists
  * Adds any new artistes to a class attribute artists
  * Ensure there are only unique artists - no duplicates!
* add_to_genre_count
  * Updates class attribute genre_count
  * Increments genre key by 1, if genre doesn’t exist in genre_count add the key and set it to 1
* add_to_artists_count
  * Updates class attribute artists_count
  * Increments artists key by 1, if artist doesn’t exist in artists_count add the key and set it to 1

#### Step 3: Push feature branch and open a PR on GitHub

* Push the branch to GitHub
* Create a Pull Request (PR) on GitHub.

#### Step 4: Merge to main

* Merge the PR into main after review.
* Pull the new merged main branch locally and delete merged feature branch (optional)

### Task 5: Document and Maintain

Best Practice documentation steps:

* Add comments to code to explain purpose and logic
* Clarify intent / functionality of code to other developers
* Add screenshot of completed work included in Markdown in README.
* Update README text to reflect the functionality of the application following https://makeareadme.com. 
* Delete any stale branches on GitHub
* Remove unnecessary/commented out code
* If needed, update git ignore to remove sensitive data

