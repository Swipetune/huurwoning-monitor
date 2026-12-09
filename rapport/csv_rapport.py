#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:59:28 2026

@author: beauschietgat
"""

import csv
from data.woning_data import lees_woningen_onder


def maak_rapport(maximumprijs, bestandsnaam):
    woningen = lees_woningen_onder(maximumprijs)
    with open(bestandsnaam, "w", newline="") as bestand:
        schrijver = csv.writer(bestand)
        schrijver.writerow(["Adres", "Prijs", "m2", "Status"])
        for woning in woningen:
            schrijver.writerow([woning.adres, woning.prijs, woning.m2, woning.status])
    return len(woningen)
