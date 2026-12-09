#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:53:15 2026

@author: beauschietgat
"""

import sqlite3
from settings import DB_PAD
from domein.bezichtiging import Bezichtiging


def lees_bezichtigingen(woning_id):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("SELECT id, woning_id, datum, notitie FROM bezichtigingen WHERE woning_id = ? ORDER BY datum", (woning_id,))
    rijen = cursor.fetchall()
    verbinding.close()
    bezichtigingen = []
    for rij in rijen:
        bezichtigingen.append(Bezichtiging(rij[0], rij[1], rij[2], rij[3]))
    return bezichtigingen


def voeg_bezichtiging_toe(bezichtiging):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("INSERT INTO bezichtigingen (woning_id, datum, notitie) VALUES (?, ?, ?)",
                   (bezichtiging.woning_id, bezichtiging.datum, bezichtiging.notitie))
    verbinding.commit()
    verbinding.close()
