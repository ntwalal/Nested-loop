#enter word
word=input("Enter a word:")
#enter the letter to check
letter=input(f"Which letter in the word {word}  do yoh ant to fins the occurance?")
#car position
i=0
#char count
count=0
#loop to find the number of time the letter has occured
while(i<len(word)):
    #check if the character is the same as the letter
    if(word[i]==letter):
        #increase the letter count
        count=count+1
    #move to the next letter
    i=i+1
#display the reesult
print(f"The letter {letter} has occured {count} times in the word {word}")
