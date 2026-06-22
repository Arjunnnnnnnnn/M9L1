import pandas as pd
import sqlite3

a='database.sqlite'
c=sqlite3.connect(a)
t=pd.read_sql("""SELECT * FROM sqlite_master WHERE type='table';""",c)
print(t)