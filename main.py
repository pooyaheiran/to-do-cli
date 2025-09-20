import csv
import datetime
import os

print(r"""
 /\_/\  
( o.o ) 
 > ^ <
""")

if not os.path.exists("activities.csv"):
    with open("activities.csv",'w',encoding='utf-8',newline='') as f:
        pass

if not os.path.exists("done.csv"):
    with open("done.csv",'w',encoding='utf-8',newline='') as f:
        pass

if not os.path.exists("expired.csv"):
    with open("expired.csv",'w',encoding='utf-8',newline='') as f:
        pass


def addWork():
        
    work = input("enter describtion: ")
    deadLineStr = (input("enter deadline time(YYYY-MM-DD HH:MM): "))
    try:
        deadLine = datetime.datetime.strptime(deadLineStr, "%Y-%m-%d %H:%M")
    except ValueError:
        print("enter like this: yyyy-mm-dd hh:mm => 2000-01-13 23:30")
        return
   
    workList = []
    workList.append(work)
    workList.append(deadLine.strftime("%Y-%m-%d %H:%M"))
    with open("activities.csv",'a',encoding='utf-8', newline='') as activities:
        csvwriter = csv.writer(activities)
        csvwriter.writerow(workList)


def showActivities():
    

    with open("activities.csv",'r',encoding='utf-8',newline='') as activities:
        csvreader = csv.reader(activities)
        for idx, i in enumerate(csvreader):
            print(f"{idx}-" + " | ".join(i))


def deleteActivities(row_index):

    rows = []
    with open("activities.csv",'r',encoding='utf-8',newline='') as activities:
        csvreader = csv.reader(activities)
        rows = [row for idx, row in enumerate(csvreader) if idx != row_index]

    with open("activities.csv", 'w', newline='', encoding='utf-8') as activities:
        csvwriter = csv.writer(activities)
        csvwriter.writerows(rows)


def cleanup():

    with open("activities.csv", 'r', encoding='utf-8', newline='') as activities:
        csvreader = csv.reader(activities)
        rowsExp = [row for row in csvreader]

    nowExp = datetime.datetime.now()
    rowsExp = [row for row in rowsExp if datetime.datetime.strptime(row[1], "%Y-%m-%d %H:%M") < nowExp]

    with open("expired.csv",'a',newline='',encoding='utf-8') as activities:
        csvwriter = csv.writer(activities)
        csvwriter.writerows(rowsExp)

    rows = []
    with open("activities.csv", 'r', encoding='utf-8', newline='') as activities:
        csvreader = csv.reader(activities)
        rows = [row for row in csvreader]
    
    now = datetime.datetime.now()
    rows = [row for row in rows if datetime.datetime.strptime(row[1], "%Y-%m-%d %H:%M") > now]

    with open("activities.csv",'w', encoding='utf-8', newline='') as activities:
        csvwriter = csv.writer(activities)
        csvwriter.writerows(rows)


def showExpired():
    
    with open("expired.csv", 'r', encoding='utf-8', newline='') as activities:
        csvreader = csv.reader(activities)
        
        for idx, i in enumerate(csvreader):
            print(f"{idx}-" + "|".join(i),"❌")



def doneActivity():
    rows = []
    showActivities()
    choose = int(input("enter activity index to done: "))

    with open("activities.csv", 'r', newline='', encoding='utf-8') as activities:
        csvreader = csv.reader(activities)
        rows = [row for row in csvreader]

    doneRows = [row for idx, row in enumerate(rows) if idx == choose]
    with open("done.csv", 'a', encoding='utf-8', newline='') as activities:
        csvwriter = csv.writer(activities)
        csvwriter.writerows(doneRows)
        
    deleteActivities(choose)


def showDone():
    
    with open("done.csv", 'r', encoding='utf-8', newline='') as done:
        csvreader = csv.reader(done)
    
        for idx, i in enumerate(csvreader):
            print(f"{idx}-"+" | ".join(i),"✅")

cleanup()

while 1:
    print("-------------------------------------------------------------------")
    operation = int(input("choose operation(1,2,3,4,5,6,-1):\n1-add activity\n"\
    "2-show activites\n3-delete activity\n4-mark as done\n5-show expired\n6-show completed\nexit with -1\n>> "))
    print("-------------------------------------------------------------------")
    match operation:
        case 1:
            addWork()
        case 2:
            showActivities()
        case 3:
            showActivities()
            delIdx = int(input("enter index to delete: "))
            deleteActivities(delIdx)
        case 4:
            doneActivity()

        case 5:
            showExpired()
        case 6:
            showDone()
        case -1:
            break
        case _:
            print("invalid choice")


