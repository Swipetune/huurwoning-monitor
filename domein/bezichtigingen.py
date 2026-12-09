#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:35:50 2026

@author: beauschietgat
"""

class Bezichtiging:
    def __init__(self, id, woning_id, datum, notitie):
        self.id = id
        self.woning_id = woning_id
        self.datum = datum
        self.notitie = notitie

    def __str__(self):
        return f"{self.datum}: {self.notitie}"
