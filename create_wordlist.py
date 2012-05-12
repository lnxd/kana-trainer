try:
    from sqlite3   import dbapi2 as sqlite
except ImportError:
    from pysqlite2 import dbapi2 as sqlite

def initiate_table(table_name):
    db_curs.execute("CREATE TABLE IF NOT EXISTS `" + table_name + "` ( id INTEGER PRIMARY KEY, main VARCHAR(20), other VARCHAR(20))")
    db_connection.commit()

def insert_in_table(table_name, m, o):
    m = m.encode("hex")
    o = o.encode("hex")
    db_curs.execute("INSERT INTO `" + table_name + "` (main, other) VALUES ('" + m + "', '" + o + "')")
    db_connection.commit()
    db_curs.execute("SELECT * FROM `" + table_name  + "` WHERE id = %s" %(db_curs.lastrowid))
    return db_curs.fetchone()

def get_m(wordlist):
    wordlist_m_   = (file(wordlist+"_m.lst")).readlines()
    wordlist_m    = []
    for item in wordlist_m_:
        wordlist_m.append(item.rstrip('\n'))
    return wordlist_m
    
def get_o(wordlist):
    wordlist_o_   = (file(wordlist+"_o.lst")).readlines()
    wordlist_o    = []
    for item in wordlist_o_:
        wordlist_o.append(item.rstrip('\n'))
    return wordlist_o

def populate_database():
    if len(get_m(wordlist)) == len(get_o(wordlist)):
        lst_m = get_m(wordlist)
        lst_o = get_o(wordlist)
        for item in lst_m:
            i = lst_m.index(item)
            insert_in_table(wordlist, lst_m[i], lst_o[i])
        items_in_wordlist = (db_curs.execute("SELECT * FROM `"+wordlist+"`")).fetchall()
        for item in items_in_wordlist:
            print (item[1]).decode("hex"), (item[2]).decode("hex")
            
print "Creating word database!"
wordlist      = "wordlist_"+(str(raw_input("Enter wordlist number: ")))
db_connection = sqlite.connect(wordlist+'.lst')
db_curs       = db_connection.cursor()
initiate_table(wordlist)

populate_database()

print "If you can see this, things ran successfully."
raw_input("Press <enter> to continue...")

