#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:19:14 2026

@author: beauschietgat
"""

from data.database import maak_tabellen
from ui.menu import start


def main():
    maak_tabellen()
    start()


if __name__ == "__main__":
    main()
