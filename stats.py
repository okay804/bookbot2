def gets_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents


def count_words(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    words=file_contents.split()
    num_words=len(words)
    print(f" Found {num_words} total words") 


def character_counting(file_path):
    unique_character={}
    with open(file_path) as f:
        file_contents = f.read()
    character=list(file_contents)
    character_lower_Case=character
    for i in character_lower_Case:
        n=i.lower()
        if n in unique_character:
            unique_character[n]+=1
        else: 
            unique_character[n]=1
    return unique_character
def sort_on(items):
    return items["num"]

def sort_characters(unique_character):
    char_num_list=[]
    for i in unique_character:
        tmp_dict={}
        tmp_dict["char"]=i
        tmp_dict["num"]=unique_character[i]
        char_num_list.append(tmp_dict)
    char_num_list.sort(reverse=True, key=sort_on)
    sorted_list=char_num_list
    for i in range(0,len(sorted_list)):
        print(f"{sorted_list[i]["char"]}: {sorted_list[i]["num"]}")
   # for i in range(0,len(sorted_list)):
      #  print(f"{sorted_list[i]['char']}:{sorted_list[i]['num']}")



