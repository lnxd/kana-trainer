# -*- coding: utf-8 -*-
from Tkinter import *
from random import choice as random
from time   import sleep
from sys    import platform

import tkMessageBox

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

a   = ["a",    "i",   "u",    "e",    "o"  ]
a_h = ["あ",   "い",   "う",   "え",   "お" ]
a_k = ["ア",   "イ",   "ウ",   "エ",   "オ" ]
k   = ["ka",   "ki",   "ku",   "ke",   "ko" ]
k_h = ["か",   "き",   "く",   "け",   "こ" ]
k_k = ["カ",   "キ",   "ク",   "ケ",   "コ" ]
g   = ["ga",   "gi",  "gu",   "ge",   "go" ]
g_h = ["が",   "ぎ",   "ぐ",   "げ",   "ご" ]
g_k = ["ガ",   "ギ",   "グ",   "ゲ",   "ゴ" ]
s   = ["sa",   "shi", "su",   "se",   "so" ]
s_h = ["さ",   "し",   "す",   "せ",   "そ" ]
s_k = ["サ",   "シ",   "ス",   "セ",   "ソ" ]
z   = ["za",   "ji",  "zu",   "ze",   "zo" ]
z_h = ["ざ",   "じ",   "ず",   "ぜ",   "ぞ" ]
z_k = ["ザ",   "ジ",   "ズ",   "ゼ",   "ゾ" ]
t   = ["ta",   "chi", "tsu",  "te",   "to" ]
t_h = ["た",   "ち",   "つ",   "て",   "と" ]
t_k = ["タ",   "チ",   "ツ",   "テ",   "ト" ]
d   = ["da",                  "de",   "do" ]
d_h = ["だ",                  "で",   "ど"  ]
d_k = ["ダ",                  "デ",   "ド"  ]
n   = ["na",  "ni",   "nu",   "ne",   "no" ]
n_h = ["な",   "に",   "ぬ",   "ね",   "の" ]
n_k = ["ナ",   "ニ",   "ヌ",   "ネ",   "ノ" ]
h   = ["ha",   "hi",   "hu",  "he",   "ho" ]
h_h = ["は",   "ひ",   "ふ",   "へ",   "ほ" ]
h_k = ["ハ",   "ヒ",   "フ",   "ヘ",   "ホ" ]
b   = ["ba",   "bi",   "bu",  "be",   "bo" ]
b_h = ["ば",   "び",   "ぶ",   "べ",   "ぼ" ]
b_k = ["バ",   "ビ",   "ブ",   "ベ",   "ボ" ]
p   = ["pa",   "pi",   "pu",  "pe",   "po" ]
p_h = ["ぱ",   "ぴ",   "ぷ",   "ぺ",   "ぽ" ]
p_k = ["パ",   "ピ",   "プ",   "ペ",   "ポ" ]
m   = ["ma",   "mi",   "mu",  "me",   "mo" ]
m_h = ["ま",   "み",   "む",   "め",   "も" ]
m_k = ["マ",   "ミ",   "ム",   "メ",   "モ" ]
r   = ["ra",   "ri",   "ru",  "re",   "ro" ]
r_h = ["ら",   "り",   "る",   "れ",   "ろ" ]
r_k = ["ラ",   "リ",   "ル",   "レ",   "ロ" ]
y   = ["ya",           "yu",          "yo" ]
y_h = ["や",            "ゆ",         "よ"  ]
y_k = ["ヤ",            "ユ",         "ヨ"  ]
na  = ["n"                                 ]
na_h= ["ん"                                ]
na_k= ["ン"                                ]

def database_get(num):
    wordlist      = "wordlist_"+str(num)
    return        (((sqlite.connect('lists/'+wordlist+'.lst')).cursor()).execute("SELECT * FROM `"+wordlist+"`")).fetchall()

def get_wordlist(num, s):
    items_in_wordlist = database_get(num)
    print "Trying to get wordlist..."
    print items_in_wordlist
    items = []
    if s == 0:
        for item in items_in_wordlist:
            items.append((item[1]).decode("hex"))
        return items
    elif s == 1:
        for item in items_in_wordlist:
            items.append((item[2]).decode("hex"))
        return items

print get_wordlist("1", 1)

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

def get_wordlist_set(self, speed):
    global main_wordlist, main_wordlist_e
    print "Getting wordlist set..."
    try:
        main_wordlist   = get_wordlist(speed, 1)
        print "Check (1) - Passed"
        main_wordlist_e = get_wordlist(speed, 0)
        print "Check (2) - Passed"
        print main_wordlist
        print main_wordlist_e
        return main_wordlist
    except:
        self.prnt( "Please enter a wordlist number that exists..." )

def get_dict(group):
    if   group ==  1: return   a
    elif group ==  2: return   k
    elif group ==  3: return   g
    elif group ==  4: return   s
    elif group ==  5: return   z
    elif group ==  6: return   t
    elif group ==  7: return   d
    elif group ==  8: return   n
    elif group ==  9: return   h
    elif group == 10: return   b
    elif group == 11: return   p
    elif group == 12: return   m
    elif group == 13: return   y
    elif group == 14: return   n
    elif group == 15: return   a + k + g + s + z + t + d + n + h + b + p + m + y + na
    elif group == 16: return a_h
    elif group == 17: return k_h
    elif group == 18: return g_h
    elif group == 19: return s_h
    elif group == 20: return z_h
    elif group == 21: return t_h
    elif group == 22: return d_h
    elif group == 23: return n_h
    elif group == 24: return h_h
    elif group == 25: return b_h
    elif group == 26: return p_h
    elif group == 27: return m_h
    elif group == 28: return y_h
    elif group == 29: return n_h
    elif group == 30: return a_h + k_h + g_h + s_h + z_h + t_h + d_h + n_h + h_h + b_h + p_h + m_h + y_h + na_h
    elif group == 31: return a_k
    elif group == 32: return k_k
    elif group == 33: return g_k
    elif group == 34: return s_k
    elif group == 35: return z_k
    elif group == 36: return t_k
    elif group == 37: return d_k
    elif group == 38: return n_k
    elif group == 39: return h_k
    elif group == 40: return b_k
    elif group == 41: return p_k
    elif group == 42: return m_k
    elif group == 43: return y_k
    elif group == 44: return n_k
    elif group == 45: return a_k + k_k + g_k + s_k + z_k + t_k + d_k + n_k + h_k + b_k + p_k + m_k + y_k + na_k

def get_vocab():
    global vocab
    return random(vocab)

def get_kana():
    global kana
    return random(kana)

def chk_used(used_kana):
    print used_kana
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
            

class GUI:
    def __init__(self, master):
        frame = Frame(master, width=300, height=500)
        frame.pack()

        #(Label(frame, image=PhotoImage(file="bg.gif"))).pack()
 
        self.title = Label(frame, text="Japanese Trainer", font=("Calibri", 13, "bold"))
        self.title.pack()
        self.title.grid(row=0, pady=10, padx=10)
 
        self.speed = Entry(frame, text="", justify=CENTER)
        self.speed.pack(side=TOP, padx=10, pady=12)
        self.speed.insert(END, "Enter Speed")
        self.speed.grid(row=0, sticky=W, pady=10, padx=10)

        self.set = Entry(frame, text="", justify=CENTER)
        self.set.pack(side=TOP, padx=10, pady=12)
        self.set.insert(END, "Enter Set")
        self.set.grid(row=0, sticky=E, pady=10, padx=10)

        self.main_ = Entry(frame, width=80, justify=CENTER)
        self.main_.pack()
        self.main_.grid(row=1, rowspan=2, sticky=W,  pady=5, padx=10)

        self.txtlbl = Entry(frame, justify=CENTER, text="", font=("Calibri", 13, "bold"), width=19)
        self.txtlbl.pack()
        self.txtlbl.grid(row=3, rowspan=2, pady=10, padx=80)

        # Row 1
 
        self.button0 = Button(frame, text="Kana Trainer", command=self.kana, width=19)
        self.button0.pack()
        self.button0.grid(row=3, rowspan=2, sticky=W, pady=10, padx=40)

        self.button1 = Button(frame, text="Vocab Trainer", command = self.vocab, width=19)
        self.button1.pack()
        self.button1.grid(row=3, rowspan=2, sticky=E, pady=10, padx=40)

        # Row 2

        self.button2 = Button(frame, text="Help", command=self.do_nothing, width=19)
        self.button2.pack()
        self.button2.grid(row=5, rowspan=2, sticky=W, pady=10, padx=40)
 
        self.button3 = Button(frame, text="About", command = self.about, width=19)
        self.button3.pack()
        self.button3.grid(row=5, rowspan=2, pady=10, padx=80)

        self.button4 = Button(frame, text="Exit", command=self.exit_g, width=19)
        self.button4.pack()
        self.button4.grid(row=5, rowspan=2, sticky=E, pady=20, padx=40)
 
    def do_nothing(self):
        self.prnt( "This command is not yet implemented..." )

    def vocab(self):
        global vocab, speed, used_vocab
        try:
            speed = int(self.speed.get()) * 1000
        except:
            self.prnt( "Please enter a speed to use..." )
        try:
            vocab = get_wordlist_set(self, (int(self.set.get())))
        except:
            self.prnt( "Please enter a set to use..." )
        print
        self.prntk( "Please get ready!..." )
        used_vocab = []
        while True:
            root.update()
            root.after(speed, self.vocabm())
            if ("finished" in self.main_.get()) or ("Interrupt" in self.main_.get()):
                break

    def vocabm(self):
        global used_vocab, speed
        try:
            self.prnt( "Please write the following word in it's opposing language: \n" )
            kl = chk_used_vocab(used_vocab)
            print "Detected Vocab: " +kl
            used_vocab.append(kl)
            print used_vocab
            self.prntk( "    " + kl )
        except:
            self.prnt( "Your set is finished. Here is what you should have:" )
            self.prntk( (str(get_opposite_wordlist("1", used_vocab)).strip("[]").replace(', None', '')).replace("'", ""))
            used_vocab = []

    def kana(self):
        global speed, kana, used_kana
        try:
            speed = int(self.speed.get()) * 1000
        except:
            self.prnt( "Please enter a speed to use..." )
        try:
            kana = get_dict(int(self.set.get()))
        except:
            self.prnt( "Please enter a set to use..." )
        print kana
        print speed
        self.prnt( "Please get ready!..." )
        used_kana = []
        while True:
            root.update()
            root.after(speed, self.kanam())
            if ("finished" in self.main_.get()) or ("Interrupt" in self.main_.get()):
                break

    def kanam(self):
        global used_kana, speed, kana
        try:
            self.prnt( "Please write the following kana: \n" )
            kl = chk_used(used_kana)
            print "Detected Kana: "+kl
            used_kana.append(kl)
            print used_kana
            self.prntk( "    " + kl )
        except:
            print "End of list occured. Possible error."
            self.prnt( "Your set is finished. Here is what you should have:" )
            usd_kana = ""
            for item in used_kana:
                usd_kana = usd_kana + item + ", "
            self.prntk( (str(usd_kana)) )
            used_kana = []
                
    def prnt(self, text):
        self.main_.delete(0, END)
        self.main_.insert(END, text)

    def prntk(self, text):
        self.txtlbl.delete(0, END)
        self.txtlbl.insert(END, text)

    def about(self):
        tkMessageBox.askokcancel("", "Made by Alex, 2012")

    def exit_g(self):
        if tkMessageBox.askokcancel("Quit", "Do you really wish to quit?"):
            root.destroy()


print disp
root = Tk()
root.wm_title("Japanese Trainer")
root.resizable(0,0)
application = GUI(root)
root.mainloop()
