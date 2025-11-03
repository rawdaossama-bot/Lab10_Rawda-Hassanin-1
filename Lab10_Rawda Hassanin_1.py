"""
Program: Word Count
Author: Rawda Hassanin
Purpose: Count the frequency of each word in a text file,
         ignoring case and punctuation.
Date: 11/2/2025
"""

from pathlib import Path
import string

# print each word and its count in alphabetical order
def printwds(data):
    for word in sorted(data.keys()):
        print (f"{word:13}{data[word]}")
    return


#Read the file and return a dictionary of word frequencies
def wordFreq(fprt):
    freq = {}
    punctchar = tuple(tuple.punctuation)
    
# read first line
    line = fprt.readline()
    while line:
    # remove punctuation
        for c in punctcharts:
            line = line.replace(c, "")

# split into words
        word = text.split
    
        for  word in words:
            tmp = word.lower   # same case to all
            fre[tmp] = freq.get(tmp,0) + 1
    
    
    # read next line
        line = fprt.readline()
    
    return freq


def main():
    #Main function to get filename, handle exceptions, and print results.
    filename = input("Enter the filename: ")
    file_path = Path(filename)

    try:
        with file_path.open("r", encoding = "utf-8") as fprt:
            freq_data = wordFreq(fprt)
            printwds(freq_data)
            
    except FileNotFoundError:
       print ("Error: File is not found. Please check the filename and try again.")
       
if __name__ == "__main__":
    main()
       
       
       
       
