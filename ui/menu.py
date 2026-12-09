#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 18:04:40 2026

@author: beauschietgat
"""

from datetime import datetime
from domein.woning import Woning
from domein.bezichtiging import Bezichtiging
from data.woning_data import lees_woningen, lees_woning, voeg_woning_toe, wijzig_status
from data.bezichtiging_data import lees_bezichtigingen, voeg_bezichtiging_toe
from rapport.csv_rapport import maak_rapport


def toon_woningen():
    woningen = lees_woningen()
    if len(woningen) == 0:
        print("Nog geen woningen.")
    for woning in woningen:
        print(woning)


def nieuwe_woning():
    adres = input("Adres: ")
    try:
        prijs = int(input("Prijs per maand: "))
        m2 = int(input("Oppervlakte in m²: "))
        voeg_woning_toe(Woning(None, adres, prijs, m2, "interesse"))
        print("Woning toegevoegd.")
    except ValueError:
        print("Prijs en oppervlakte moeten gehele getallen zijn.")


def nieuwe_status():
    statussen = ["interesse", "bezocht", "afgewezen"]
    toon_woningen()
    try:
        woning_id = int(input("Nummer van de woning: "))
        if lees_woning(woning_id) is None:
            print("Woning niet gevonden.")
        else:
            status = input("Nieuwe status (interesse, bezocht, afgewezen): ")
            if status in statussen:
                wijzig_status(woning_id, status)
                print("Status gewijzigd.")
            else:
                print("Onbekende status.")
    except ValueError:
        print("Typ het nummer van de woning.")


def nieuwe_bezichtiging():
    toon_woningen()
    try:
        woning_id = int(input("Nummer van de woning: "))
        if lees_woning(woning_id) is None:
            print("Woning niet gevonden.")
        else:
            datum = input("Datum (jjjj-mm-dd): ")
            datetime.strptime(datum, "%Y-%m-%d")
            notitie = input("Notitie: ")
            voeg_bezichtiging_toe(Bezichtiging(None, woning_id, datum, notitie))
            print("Bezichtiging toegevoegd.")
    except ValueError:
        print("Typ een nummer, en een datum zoals 2026-12-10.")


def toon_bezichtigingen():
    toon_woningen()
    try:
        woning_id = int(input("Nummer van de woning: "))
        bezichtigingen = lees_bezichtigingen(woning_id)
        if len(bezichtigingen) == 0:
            print("Geen bezichtigingen gevonden.")
        for bezichtiging in bezichtigingen:
            print(bezichtiging)
    except ValueError:
        print("Typ het nummer van de woning.")


def nieuw_rapport():
    try:
        maximumprijs = int(input("Maximumprijs per maand: "))
        aantal = maak_rapport(maximumprijs, "rapport.csv")
        print(f"{aantal} woningen geschreven naar rapport.csv")
    except ValueError:
        print("Typ een geheel getal.")


def start():
    keuze = ""
    while keuze != "0":
        print()
        print("1. Toon alle woningen")
        print("2. Voeg een woning toe")
        print("3. Wijzig de status van een woning")
        print("4. Voeg een bezichtiging toe")
        print("5. Toon de bezichtigingen van een woning")
        print("6. Maak een rapport (csv)")
        print("0. Stoppen")
        keuze = input("Keuze: ")
        if keuze == "1":
            toon_woningen()
        elif keuze == "2":
            nieuwe_woning()
        elif keuze == "3":
            nieuwe_status()
        elif keuze == "4":
            nieuwe_bezichtiging()
        elif keuze == "5":
            toon_bezichtigingen()
        elif keuze == "6":
            nieuw_rapport()
        elif keuze != "0":
            print("Onbekende keuze.")
