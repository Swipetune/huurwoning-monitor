#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:51:58 2026

@author: beauschietgat
"""

import sqlite3
from settings import DB_PAD
from domein.woning import Woning


def lees_woningen():
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("SELECT id, adres, prijs, m2, status FROM woningen ORDER BY prijs")
    rijen = cursor.fetchall()
    verbinding.close()
    woningen = []
    for rij in rijen:
        woningen.append(Woning(rij[0], rij[1], rij[2], rij[3], rij[4]))
    return woningen


def lees_woning(woning_id):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("SELECT id, adres, prijs, m2, status FROM woningen WHERE id = ?", (woning_id,))
    rij = cursor.fetchone()
    verbinding.close()
    if rij is None:
        return None
    return Woning(rij[0], rij[1], rij[2], rij[3], rij[4])


def lees_woningen_onder(maximumprijs):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("SELECT id, adres, prijs, m2, status FROM woningen WHERE prijs <= ? ORDER BY prijs", (maximumprijs,))
    rijen = cursor.fetchall()
    verbinding.close()
    woningen = []
    for rij in rijen:
        woningen.append(Woning(rij[0], rij[1], rij[2], rij[3], rij[4]))
    return woningen


def voeg_woning_toe(woning):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("INSERT INTO woningen (adres, prijs, m2, status) VALUES (?, ?, ?, ?)",
                   (woning.adres, woning.prijs, woning.m2, woning.status))
    verbinding.commit()
    verbinding.close()


def wijzig_status(woning_id, status):
    verbinding = sqlite3.connect(DB_PAD)
    cursor = verbinding.cursor()
    cursor.execute("UPDATE woningen SET status = ? WHERE id = ?", (status, woning_id))
    verbinding.commit()
    verbinding.close()
