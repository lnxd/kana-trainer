# Kana Trainer

A 2012-era drill trainer for Japanese kana and vocabulary to assist my highschool classmates, written in Python 2. It shows one kana or word at a time, on a timer, for you to write down, then lists the answers.

It started as a terminal program (`kana.py`) and became a Tkinter window (`kana.pyw`). The word lists in `lists/` are small SQLite files in the format `create_wordlist.py` makes: weekdays, parts of the body, fruit and a set of mixed words and phrases.

## Running it

It needs Python 2 with Tkinter and SQLite, and runs from its own folder. `setup.py` and `compile.cmd` package it for Windows with py2exe. The terminal version looks for word lists beside it, and that commit doesn't have any. Vocabulary set 3 doesn't load because its table is named for set 4.