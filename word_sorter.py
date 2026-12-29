import string as ss
print("Word Sorter First Prototype activated...")

file_path = input("Please enter the absolute file path of your text file. Do remove quotation marks from both ends. : ")

with open(file = file_path, encoding = "utf-8") as file :
    word_list = file.read().translate(str.maketrans("","",ss.punctuation)).split()

word_score_list = [] 
for word in word_list:
    split_word = list(word.lower())
    word_value = 0
    for letter in split_word:
        if letter.isdigit():
            word_value += 0
        elif letter == "a":
            word_value += 1
        elif letter == "b":
            word_value += 2
        elif letter == "c":
            word_value += 3
        elif letter == "d":
            word_value += 4
        elif letter == "e":
            word_value += 5
        elif letter == "f":
            word_value += 6
        elif letter == "g":
            word_value += 7
        elif letter == "h":
            word_value += 8
        elif letter == "i":
            word_value += 9
        elif letter == "j":
            word_value += 10
        elif letter == "k":
            word_value += 11
        elif letter == "l":
            word_value += 12
        elif letter == "m":
            word_value += 13
        elif letter == "n":
            word_value += 14
        elif letter == "o":
            word_value += 15
        elif letter == "p":
            word_value += 16
        elif letter == "q":
            word_value += 17
        elif letter == "r":
            word_value += 18
        elif letter == "s":
            word_value += 19
        elif letter == "t":
            word_value += 20
        elif letter == "u":
            word_value += 21
        elif letter == "v":
            word_value += 22
        elif letter == "w":
            word_value += 23
        elif letter == "x":
            word_value += 24
        elif letter == "y":
            word_value += 25
        elif letter == "z":
            word_value += 26   
    word_score_list.append((word, word_value))


for i in range(1,len(word_score_list)):
    temp_value = word_score_list[i]
    j = i - 1
    while j >= 0 and word_score_list[j][1] > temp_value[1] :
        word_score_list[j +1] = word_score_list[j]
        j -= 1
    word_score_list[j+1] = temp_value    
   

final_filepath = "C:\\Users\\HP\\Desktop\\unbound_text.txt"

with open(file=final_filepath, encoding = "utf-8", mode = "w") as file:
    for word,score in word_score_list:
        file.write(f"Score : {score}, and word is: {word} \n")
        
