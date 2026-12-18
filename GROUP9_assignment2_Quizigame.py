'''PFP - AI1801  group 9

Le Nhat Truong - CE181823 - leader
Nguyen Khanh Trinh - CE182226
Nguyen Ngo Nhat Nam - CE181939
Nguyen Trung Truc - CE181944'''

import webbrowser
from random import randint, sample

class color:
   PURPLE = '\033[95m'
   CYAN = '\033[96m'
   DARKCYAN = '\033[36m'
   BLUE = '\033[94m'
   GREEN = '\033[92m'
   YELLOW = '\033[93m'
   RED = '\033[91m'
   BOLD = '\033[1m'
   UNDERLINE = '\033[4m'
   END = '\033[0m'

def bubblesort(score, name: list):
    swapped = False
    for n in range(len(score)-1, 0, -1):
        for i in range(n):
            if score[i] < score[i + 1]:
                    
                swapped = True
                score[i], score[i + 1] = score[i + 1], score[i]
                name[i] , name[i+1] = name[i+1], name[i]
                
        if not swapped:
            return


def inputQ():
    Qbank = open("Qbank", 'a') # mở file ngân hàng câu hỏi
    while True:
        print("Enter you choice:" + '\n'
        "1) Add a question." + '\n'
        "2) Turn Back." + '\n')
        try:
            choice = int(input('>>'))
        except: continue
        if choice == 1:
            
            ques = input("Enter question: ")
            op1 = input("option 1: ")
            op2 = input("option 2: ")
            op3 = input("option 3: ")
            ans = None
            while ans not in [1,2,3]:
                try:
                    ans = int(input("Answer 1 or 2 or 3: "))
                except: pass
                    
            Qbank.write(f'{ques}|{op1}|{op2}|{op3}|{ans}' + '\n')
            print("You have successfully added a question!.")
        elif choice == 2:
            print("~Turn back~~~") 
            Qbank.close()
            break 
        else:
            print(color.RED + "Please just enter 1 or 2!" + color.END)


def playQ():
    
    try: # từ đây
        Qbank = open("Qbank", 'r')    
    except: 
        print(color.RED + "There are no question!" + color.END)
        return inputQ()
    lines = Qbank.readlines()
    N = len(lines)
    Qbank.close()
    if N < 1:
        print(color.RED + "There are no question!" + color.END)
        return inputQ() # đến đây: làm việc với Qbank xem có câu hỏi chưa (điều kiện để chơi game)

    players = [] # từ đây
    try:
        user = open("DataRank", "r")
    except:
        user = open("DataRank", "a")
    userl = user.readlines()
    M = len(userl)
    if M > 0:
        print(color.YELLOW + 'There are people played this game' + color.END)
        for i in userl:
            a,b = i.strip().split('|')
            print(color.CYAN + a + color.END)
            l = [a,b]
            players.append(l)
    user.close() #đến đây: làm việc với DataRank in ra danh sách người chơi để (new) user nhập name của mình đúng, 
                 #chuẩn bị cập nhật lại DataRank 
    
    name = input("What's your name? ")
    
#readQ

    ques = ['0']  # không dùng đến phần tử thứ 0
    for i in range(0, N): #nạp câu hỏi vào mảng
        temp = lines[i]
        ques.append(temp)
    
    n = 10 # randint(1,N) #random số lượng câu hỏi.
    print(color.GREEN + f'You have to do {n} question, Good luck!' + color.END + '\n')
    score = 10/n #điểm mỗi câu đúng
    grade = 0 #điểm tổng
    listQ = sample(range(1,N+1), n) #chọn những câu hỏi trong số n câu hỏi.
    _ = 1
    for i in listQ:
        question, option1, option2, option3, answer = ques[i].strip().split('|')
        print(f"Question {_}:", question)
        print('1.', option1)
        print('2.', option2)
        print('3.', option3)
        _ += 1
        while True:
            try:
                choice = int(input('Do you choose 1 or 2 or 3? '))
                if choice < 4 and choice > 0:
                    break
            except:
                continue
        
        if choice == int(answer):
            print(color.PURPLE + "You have chosen the correct option!" + color.END )
            grade += score
    grade = round(grade, 2)
    if grade > 5:
        print(color.PURPLE + 'Congratulations you have achieved', grade,  'points.' + color.END)
    else:
        print(color.PURPLE + 'You have achieved', grade,  'points. Please try next time!' + color.END)

    ### Cập nhật thông tin mới vào DataRank
    user = open("DataRank", "w") #xóa hết để ghi lại
    if M > 0 and name in [players[i][0] for i in range(M)]: #nếu DataRank có tồn tại Hạng và có tồn tại tên 'name' trong đó
        for i in range(M): 
            if name == players[i][0]: # đi tìm name
                if grade > float(players[i][1]):
                    players[i][1] = grade
            user.write(f'{players[i][0]}|{players[i][1]}' '\n')

    elif M == 0:  # nếu là vắng (rỗng), thì đây là người chơi đầu tiên
        user.write(str(name) + '|' + str(grade) + '\n')

    else:  #nếu có tồn tại Hạng những người chơi khác trong DataRank và đây là một cái name mới.
        l = [name,grade]
        players.append(l)
        for i in range(0,M+1):
            user.write(f'{players[i][0]}|{players[i][1]}' '\n')
    user.close()
    

def gold_board():
    try:
        user = open('Datarank', 'r')
    except:
        print("There are not any players!")
        return
    
    datarank = user.readlines()
    if len(datarank) == 0:
        print("There are not any players!")
        return
    
    listname = []
    listscore = []
    for line in datarank:
        once = line.strip().split('|')
        name = once[0]
        score = float(once[1])
        listname.append(name)
        listscore.append(score)
    
    N = len(datarank)
    user.close()
    if N == 1: 
        print('1.', name, score)
    else:
        bubblesort(listscore, listname)
        top = 1
        addtop = -1
        for i in range(0, N):
            addtop += 1
            if listscore[i-1] > listscore[i]:
                top += addtop
                addtop = 0
            print(color.GREEN, str(top)+'.',(' ' * (4 - len(str(top)))),listname[i], ('_' * (30 - len(listname[i]))), listscore[i], color.END)
            

def go_to_googleforms():
    url = "https://docs.google.com/forms/d/e/1FAIpQLSdefZcCM8z0pLHgBE30YP0Ciq-KQARldvmAwp2d4CA0oRKQww/viewform?usp=sf_link"
    webbrowser.open(url)


while True:
    print(color.RED + ''' ==================================
|             QUIZ  GAME           |
|             ----------           |
| 1. Play game                     |
| 2. Show the player lists         |
| 3. Create / update question bank |
| 4. Feedback/report bugs          |
| 0. Exit                          |
 ==================================''' + color.END)
    try:
        choice = int(input('Enter your choice '))
    except: continue

    if choice == 1:
        playQ()
    elif choice == 2:
        gold_board()
    elif choice == 3:
        inputQ()
    elif choice == 4:
        go_to_googleforms()
    elif choice == 0:
        print(color.BLUE + 'Good bye.' + color.END)
        break
