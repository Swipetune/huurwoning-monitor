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
    



def vul_voorbeelden():
    woningen = [
        ("Kortrijksestraat 12, Brugge", 850, 65, "interesse"),
        ("Stationsplein 4, Kortrijk", 720, 48, "bezocht"),
        ("Veldstraat 87, Gent", 990, 80, "afgewezen"),
        ("Lange Nieuwstraat 3, Roeselare", 650, 55, "interesse"),
    ]
    bezichtigingen = [
        (2, "2026-12-05", "Lichte keuken, weinig opbergruimte"),
        (3, "2026-12-07", "Te duur voor de grootte"),
    ]
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    for woning in woningen:
        cursor.execute("INSERT INTO woningen (adres, prijs, m2, status) VALUES (?, ?, ?, ?)", woning)
    for bezichtiging in bezichtigingen:
        cursor.execute("INSERT INTO bezichtigingen (woning_id, datum, notitie) VALUES (?, ?, ?)", bezichtiging)
    verbinding.commit()
    verbinding.close()
