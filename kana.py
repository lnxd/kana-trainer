#!/usr/bin/python
from os     import system as cmd
from random import choice as random
from time   import sleep
from sys    import platform

try:
    from sqlite3 import dbapi2 as sqlite
except ImportError:
    from pysqlite2 import dbapi2 as sqlite

"""'''''''''''''''''''''''''''''''

      Kana Training Program
      
            Created by
            
         Alex

        Development Period
        
            03/05/2012
          - 03/05/2012

'''''''''''''''''''''''''''''''"""    

disp = ("""
Kana Training, Ver 1.0

""")

a = ["a",   "i",   "u",   "e",   "o"]
k = ["ka",  "ki",  "ku",  "ke",  "ko"]
g = ["ga",  "gi",  "gu",  "ge",  "go"]
s = ["sa",  "shi", "su",  "se",  "so"]
z = ["za",  "ji",  "zu",  "ze",  "zo"]
t = ["ta",  "chi", "tsu", "te",  "to"]
d = ["da",         "du",  "de",  "do"]
n = ["na",  "ni",  "nu",  "ne",  "no"]
h = ["ha",  "hi",  "hu",  "he",  "ho"]
b = ["ba",  "bi",  "bu",  "be",  "bo"]
p = ["pa",  "pi",  "pu",  "pe",  "po"]
m = ["ma",  "mi",  "mu",  "me",  "mo"]
y = ["ya",         "yu",         "yo"]
n = ["n"]

def database_get(num):
    wordlist      = "wordlist_"+num
    return        (((sqlite.connect(wordlist+'.lst')).cursor()).execute("SELECT * FROM `"+wordlist+"`")).fetchall()

def get_wordlist(num, s):
    items_in_wordlist = database_get(num)
    items = []
    if s == 0:
        for item in items_in_wordlist:
            items.append((item[1]).decode("hex"))
        return items
    elif s == 1:
        for item in items_in_wordlist:
            items.append((item[2]).decode("hex"))
        return items

def get_opposite_wordlist(num, used):
    global main_wordlist, main_wordlist_e
    items = []
    index = []
    value = []
    for item in used:
        if item != None:
            index.append(main_wordlist.index(item))
    for item in index:
        value.append(main_wordlist_e[item])
    return value

def get_dict(group):
    if   group == 1:
        return a
    elif group == 2:
        return k
    elif group == 3:
        return g
    elif group == 4:
        return s
    elif group == 5:
        return z
    elif group == 6:
        return t
    elif group == 7:
        return d
    elif group == 8:
        return n
    elif group == 9:
        return h
    elif group == 10:
        return b
    elif group == 11:
        return p
    elif group == 12:
        return m
    elif group == 13:
        return y
    elif group == 14:
        return n
    elif group == 15:
        return a + k + g + s + z + t + d + n + h + b + p + m + y + n

def get_speed():
    global speed
    print disp
    while True:
        speed = raw_input("Please enter a time in seconds between 1 and 5 to use: ")
        try:
            speed = int(speed)
            if (speed <= 5) and (speed >= 1):
                return speed
            else:
                clear()
                print disp
                print "Please enter a number between 1 and 5."
        except:
            clear()
            print disp
            print "Please enter a number between 1 and 5."

def get_set():
    print disp
    while True:
        speed = raw_input("Please enter a set number between 1 and 15 to use: ")
        try:
            speed = int(speed)
            if (speed <= 15) and (speed >= 1):
                return speed
            else:
                clear()
                print disp
                print "Please enter a number between 1 and 15."
        except:
            clear()
            print disp
            print "Please enter a number between 1 and 15."

def get_wordlist_set():
    global main_wordlist, main_wordlist_e
    print disp
    while True:
        speed = raw_input("Please enter wordlist number: ")
        try:
            speed = speed
            try:
                main_wordlist   = get_wordlist(speed, 1)
                main_wordlist_e = get_wordlist(speed, 0)
                return get_wordlist(speed, 1)
            except:
                print "Please enter a wordlist number that exists..."
        except:
            clear()
            print disp
            print "Please enter a number."

def clear():
    if "win" in platform: cmd("cls")
    if "lin" in platform: cmd("clear")

def get_kana():
    global kana
    return random(kana)

def get_vocab():
    global vocab
    return random(vocab)

def chk_used(used_kana):
    numlpo = 0
    while numlpo < 50:
        numlpo = numlpo + 1
        kana = get_kana()
        if kana not in used_kana: return kana

def chk_used_vocab(used_kana):
    numlpo = 0
    while numlpo < 50:
        numlpo = numlpo + 1
        vocab = get_vocab()
        if vocab not in used_vocab: return vocab

def k_main():
    global used_kana, speed
    used_kana = []
    while True:
        try:
            clear()
            print disp
            print "Please write the following kana: \n"
            kl = chk_used(used_kana)
            used_kana.append(kl)
            print "    " + kl
            sleep(speed)
        except:
            clear()
            print disp
            print
            print "Your set is finished. Here is what you should have:"
            print
            print (str(used_kana).strip("[]").replace(', None', '')).replace("'", "")
            used_kana = []
            print
            raw_input("Press enter to continue...")
            clear()

def v_main():
    global used_vocab, speed
    used_vocab = []
    while True:
        try:
            clear()
            print disp
            print "Please write the following word in it's opposing language: \n"
            kl = chk_used_vocab(used_vocab)
            used_vocab.append(kl)
            print "    " + kl
            sleep(speed)
        except:
            clear()
            print disp
            print
            print "Your set is finished. Here is what you should have:"
            print
            print (str(get_opposite_wordlist("1", used_vocab)).strip("[]").replace(', None', '')).replace("'", "")
            used_vocab = []
            print
            raw_input("Press enter to continue...")
            clear()

##      Initiate      ##
def kana():
    global kana
    if "win" in platform: cmd("title Kana Trainer")
    kana = get_dict(get_set())
    clear()
    speed = get_speed()
    clear()
    print disp
    print "Please get ready!..."
    sleep(5)
    k_main()

def vocab():
    global vocab
    if "win" in platform: cmd("title Vocab Trainer")
    vocab = get_wordlist_set()
    clear()
    speed = get_speed()
    clear()
    print disp
    print "Please get ready!..."
    sleep(5)
    v_main()

def gui():
    clear()
    print disp
    option = raw_input("""

    (1) Kana  Trainer
    (2) Vocab Trainer

    : """)
    if option == "1":
        clear()
        kana()
    elif option == "2":
        clear()
        vocab()
    gui()

gui()
