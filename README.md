# Advent Of Code 2026
These are my scripts for the puzzles at https://adventofcode.com/2026 . Same as the previous years, I will be uploading all days that I solve with a short commentary on thought process/description. All the puzzles (so far) have been solved without looking up any hint related to the event and without using AI. Note that my naming process for the input texts is input + the date. So for the first day it was input1.txt, the second day input2.txt... etc.

# Day 1
The first puzzle was fairly simple, it gave us a list of ids and we had to count the number of occurrences for each id. Part 1 wants us to find the three ids with the most occurrences, and part 2 the three with the least. Assuming that the solution is unique, we simply sort them by number of occurrences.

# Day 2
This was also a simple but a bit interesting puzzle, we had a strip of repeating characters and instructions on which character to jump to next. I solved part 1 by modular arithmetic, assigning a value to each character and then just subtracting the value of my character from the value of the target and adding the period of the strip if the length is negative. For part 2 we had to follow an optimized version of the instructions to increase the length of the path. These new instructions though, are very easy to parse as we just need the number of target characters of each type and to multiply that by the periodicity (taking into account a loss of 1 step when switching between characters for the target).

# Day 3
The puzzle in Day 3 involved counting the number of squares in a given pattern. Part 1 was fairly easy as it just involved squares aligned with the grid so from a given position we just need to check right, down and downright for every length. Part 2 was the first part in this Advent that required some thought. I solved it by just checking to the right and up of the chosen position and seeing if a square forms. I also optimized it so that it couldn't check for impossible squares (i.e. squares where some of the vertices are out of bounds). I imagine there are faster ways, such as forgetting the grid and just making a list of the positions of the vertices and comparing to see if squares form but I am ok with my slower solution. 

# Day 4
For day 4 we had to look at a bunch of strings of characters (with some characters being wild cards) and determine the shortest string that when repeated periodically, would produce the input. Solution was done by checking whether the string was compatible for each period from lowest to highest. The wild cards were forced to turn into a specific symbol if they were a multiple of the period away from a known symbol. For part 2 the only difference was that the bunch of strings were actually one big string and we had to find the period on that. Fortunately the previous method worked without any modification

# Day 5
For day 5 we had a bunch of inputs that would modify a number. For part 1 we just needed to figure out all numbers that are producible with at most three inputs. For part 2 we had to figure out all possible 4-digit (or less) numbers that are producible with our buttons. Part 1 was done by following every combination of instructions. Part 2 was done by just iterating over the already produced numbers and producing more starting from them and then repeating the process.

# Day 6
Day 6 was quite interesting, we were given a grid of numbers but only in the form of which number neighbors which in the grid. Part 1 asked us to find the number in the center of the grid. I did that by first calculating the length of the grid (by taking the square root of the total number of elements there and offsetting it by one). Then I searched for which numbers had a distance from the corners of exactly 1 grid length. The intersection of all these numbers should be (and was) the center element. For part 2, the puzzle gave us the real coordinates of three elements and asked us to find the coordinates of another. The reason it was tricky was because our grid does not necessarily align with the one from the input. Instead, it may be offset, rotated, or flipped. After checking all possible combinations of the latter 2 (which also constitutes the dihedral group of the square), I managed to align the grid with the given points and extracted the coordinates of the needed point.

# Day 7
Yet to be fully solved

# Day 8
Day 8 was quite fun the premise involved taking an initial seed and extending it through an algorithmic method and then reading off some far away digits. Part 1 was easy as it only involved extending it a few dozen digits away. Part 2 required us to read off digits ~10^14 digits into the extended seed. Obviously, extending it normally and reading was not an option. I opted for taking the position of the digits I needed to read and essentially running the algorithm in reverse to find out what digit in the initial seed it corresponds to. In the end, I ended up doing it digit by digit, but it can probably be done more collectively, overall, it needed less than a minute to run but could have been improved with minor changes.  
