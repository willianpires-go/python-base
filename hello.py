#!/usr/bin/env python3
"""Hello World multi-languages

You need variable LANG configurated 
for example : 
    export LANG-pt_BR

Execute:

    python3 hello.py
    or
    ./hello.py    

"""                                                                           
__version__ = "0.0.1"
__author__ = "Willian"
__license__ = "Unlicense"

import os 

current_langue = os.getenv("LANG", "en_US")[:5]

msg = "Hello, World!"

if current_langue == "pt_BR":
    msg = "Ola, Mundo!"
elif current_langue == "it_IT":
    msg = "Ciao, Mondo!"
elif current_langue == "es_SP":
    msg = "Hola, Mundo"
elif current_langue == "fr_FR":
    msg = "Bonjour, Monde"
    
print(msg)

