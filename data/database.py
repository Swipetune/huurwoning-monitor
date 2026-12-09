#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 16:34:41 2026

@author: beauschietgat
"""

import sqlite3
from settings import DB_PAD

def maak_tabellen():
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS woningen 
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         adres TEXT,
         prijs INTEGER,
         m2 INTEGER,
         status TEXT)
    
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bezichtigingen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        woning_id INTEGER,
        datum TEXT,
        notitie TEXT
    )"""
    )
    verbinding.commit()
    verbinding.close()
    

