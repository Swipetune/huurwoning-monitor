#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:31:43 2026

@author: beauschietgat
"""

class Woning:
    def __init__(self, id, adres, prijs, m2, status):
        self.id = id
        self.adres = adres
        self.prijs = prijs
        self.m2 = m2
        self.status = status

    def __str__(self):
        return f"{self.id}. {self.adres} - €{self.prijs} per maand - {self.m2} m² - {self.status}"
