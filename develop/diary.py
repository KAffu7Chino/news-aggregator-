import os
from datetime import datetime

def write_diary():
    content = input("write something today?\n")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open("diary.txt", "a", encoding="utf-8")as f:
        f.write(f"[{now}]\n{content}\n---\n")
    print("have saved!")

def read_diary():
    print("\n--- diary ---")
    with open("diary.txt", "r", encoding="utf-8")as f:
        print(f.read())

def search_diary():
    keyword = input("search the key:").strip()
    print(f"\n--- include '{keyword}' `s dairy---")
    with open("diary.txt", "r", encoding = "utf-8")as f:
        found = False
        for line in f:
            if keyword in line:
                print(line.strip())
                found = True
        if not found:
            print("not found")   


while True:
    print("\n1. write diary 2. read dairy. 3 search diary. 4 quit")
    c = input().strip()
    if c == "1":
        write_diary()
    elif c == "2":
        read_diary()
    elif c == "4":
        break 
    elif c == "3":
        search_diary()