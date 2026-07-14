# -*- coding: utf-8 -*-22222
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

import tkinter as tk
<EXPRESION> ::= <P,R><LIBRERIA><P,R><VARIABLE>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<LIBRERIA> ::= tkinter

PROCESADORES = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "Intel Core i7-12700K (Socket: LGA1700)": {"socket": "LGA1700", "consumo": 125, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i5-6500 (Socket: LGA1151)": {"socket": "LGA1151", "consumo": 65, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i3-10100F (Socket: LGA1200)": {"socket": "LGA1200", "consumo": 65, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 5 5600X (Socket: AM4)": {"socket": "AM4", "consumo": 65, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 7 5800X3D (Socket: AM4)": {"socket": "AM4", "consumo": 105, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i9-13900K (Socket: LGA1700)": {"socket": "LGA1700", "consumo": 253, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i5-12400F (Socket: LGA1700)": {"socket": "LGA1700", "consumo": 65, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i7-10700K (Socket: LGA1200)": {"socket": "LGA1200", "consumo": 125, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 9 7950X (Socket: AM5)": {"socket": "AM5", "consumo": 170, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 5 7600X (Socket: AM5)": {"socket": "AM5", "consumo": 105, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Celeron G5905 (Socket: LGA1200)": {"socket": "LGA1200", "consumo": 58, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 3 4100 (Socket: AM4)": {"socket": "AM4", "consumo": 65, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i9-14900K (Socket: LGA1700)": {"socket": "LGA1700", "consumo": 253, "graficos": True},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "AMD Ryzen 5 5500 (Socket: AM4)": {"socket": "AM4", "consumo": 65, "graficos": False},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

    "Intel Core i5-13600K (Socket: LGA1700)": {"socket": "LGA1700", "consumo": 125, "graficos": True}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO> | <BOOLEANO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<BOOLEANO> ::= True | False

}
<EXPRESION> ::= }

TARJETAS_MADRES = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "ASUS Prime Z690-P": {"socket": "LGA1700", "ram": "DDR4", "forma": "ATX", "puertos_m2": 3, "consumo": 70},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASUS Prime B250M-PLUS (Socket: LGA1151)": {"socket": "LGA1151", "ram": "DDR4", "forma": "Micro-ATX", "puertos_m2": 1, "consumo": 50},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "MSI B550 TOMAHAWK (Socket: AM4)": {"socket": "AM4", "ram": "DDR4", "forma": "ATX", "puertos_m2": 2, "consumo": 60},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Gigabyte H410M S2H (Socket: LGA1200)": {"socket": "LGA1200", "ram": "DDR4", "forma": "Micro-ATX", "puertos_m2": 1, "consumo": 45},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASRock X670E Taichi (Socket: AM5)": {"socket": "AM5", "ram": "DDR5", "forma": "ATX", "puertos_m2": 4, "consumo": 90},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "MSI PRO B650M-A WIFI (Socket: AM5)": {"socket": "AM5", "ram": "DDR5", "forma": "Micro-ATX", "puertos_m2": 2, "consumo": 60},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASUS Prime H510M-E (Socket: LGA1200)": {"socket": "LGA1200", "ram": "DDR4", "forma": "Micro-ATX", "puertos_m2": 1, "consumo": 40},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Gigabyte Z790 AORUS ELITE (Socket: LGA1700)": {"socket": "LGA1700", "ram": "DDR5", "forma": "ATX", "puertos_m2": 4, "consumo": 80},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "MSI B450 TOMAHAWK MAX II (Socket: AM4)": {"socket": "AM4", "ram": "DDR4", "forma": "ATX", "puertos_m2": 1, "consumo": 55},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASUS TUF GAMING B760M-PLUS (Socket: LGA1700)": {"socket": "LGA1700", "ram": "DDR5", "forma": "Micro-ATX", "puertos_m2": 2, "consumo": 65},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Gigabyte B550M DS3H (Socket: AM4)": {"socket": "AM4", "ram": "DDR4", "forma": "Micro-ATX", "puertos_m2": 1, "consumo": 50},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASRock B660M-ITX (Socket: LGA1700)": {"socket": "LGA1700", "ram": "DDR4", "forma": "Mini-ITX", "puertos_m2": 1, "consumo": 50},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "MSI MEG X670E ACE (Socket: AM5)": {"socket": "AM5", "ram": "DDR5", "forma": "ATX", "puertos_m2": 4, "consumo": 100},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ASUS Prime A320M-K (Socket: AM4)": {"socket": "AM4", "ram": "DDR4", "forma": "Micro-ATX", "puertos_m2": 0, "consumo": 35}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>,<PAR>,<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

MEMORIAS_RAM = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "Corsair Vengeance 32GB (2x16GB) DDR4": {"ram": "DDR4", "consumo": 10},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Kingston Fury 16GB (2x8GB) DDR4": {"ram": "DDR4", "consumo": 6},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AORUS 32GB (2x16GB) DDR5": {"ram": "DDR5", "consumo": 12},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Crucial Basics 8GB (1x8GB) DDR4": {"ram": "DDR4", "consumo": 3},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "G.Skill Trident Z RGB 16GB (2x8GB) DDR4": {"ram": "DDR4", "consumo": 7},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Corsair Dominator Platinum 64GB (2x32GB) DDR5": {"ram": "DDR5", "consumo": 15},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Kingston ValueRAM 4GB (1x4GB) DDR4": {"ram": "DDR4", "consumo": 2},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Patriot Viper Steel 16GB (2x8GB) DDR4": {"ram": "DDR4", "consumo": 6},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "XPG Spectrix D41 32GB (2x16GB) DDR4": {"ram": "DDR4", "consumo": 10},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "TeamGroup T-Force Delta 32GB (2x16GB) DDR5": {"ram": "DDR5", "consumo": 11},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "G.Skill Flare X5 64GB (2x32GB) DDR5": {"ram": "DDR5", "consumo": 14},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Corsair Vengeance LPX 16GB (1x16GB) DDR4": {"ram": "DDR4", "consumo": 5},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Kingston Fury Beast 8GB (1x8GB) DDR5": {"ram": "DDR5", "consumo": 4},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "ADATA XPG Lancer 16GB (1x16GB) DDR5": {"ram": "DDR5", "consumo": 6},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Crucial 8GB (1x8GB) DDR4": {"ram": "DDR4", "consumo": 3}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

TARJETAS_GRAFICAS = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "Sin Gráfica Dedicada (Usar integrados)": {"consumo": 0},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA GTX 1660 Super": {"consumo": 125},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA RTX 3060 12GB": {"consumo": 170},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AMD RX 6700 XT 12GB": {"consumo": 230},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA RTX 4070 12GB": {"consumo": 200},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA RTX 4090 24GB": {"consumo": 450},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA RTX 3080 10GB": {"consumo": 320},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA RTX 4060 Ti 8GB": {"consumo": 160},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA GTX 1050 Ti 4GB": {"consumo": 75},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AMD RX 7900 XTX 24GB": {"consumo": 355},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AMD RX 7600 8GB": {"consumo": 165},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AMD RX 580 8GB": {"consumo": 185},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "AMD RX 6500 XT 4GB": {"consumo": 107},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Intel Arc A770 16GB": {"consumo": 225},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NVIDIA GT 1030 2GB": {"consumo": 30}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

ALMACENAMIENTO = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "WD Blue SA510 500GB (SSD SATA)": {"tipo": "SATA", "consumo": 2},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Kingston A400 1TB (SSD SATA)": {"tipo": "SATA", "consumo": 3},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Samsung 980 PRO 1TB (M.2 NVMe)": {"tipo": "M.2", "consumo": 6},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Crucial P3 500GB (M.2 NVMe)": {"tipo": "M.2", "consumo": 4},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Seagate Barracuda 2TB (HDD SATA)": {"tipo": "SATA", "consumo": 8},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "WD Black SN850X 2TB (M.2 NVMe)": {"tipo": "M.2", "consumo": 7},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Kingston NV2 1TB (M.2 NVMe)": {"tipo": "M.2", "consumo": 4},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Corsair MP600 PRO 2TB (M.2 NVMe)": {"tipo": "M.2", "consumo": 8},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Samsung 870 EVO 1TB (SSD SATA)": {"tipo": "SATA", "consumo": 3},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Crucial MX500 2TB (SSD SATA)": {"tipo": "SATA", "consumo": 4},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Adata SU650 240GB (SSD SATA)": {"tipo": "SATA", "consumo": 2},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Toshiba X300 4TB (HDD SATA)": {"tipo": "SATA", "consumo": 10},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "WD Purple 8TB (HDD SATA)": {"tipo": "SATA", "consumo": 12},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Seagate IronWolf 4TB (HDD SATA)": {"tipo": "SATA", "consumo": 9},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Sabrent Rocket 4 Plus 1TB (M.2 NVMe)": {"tipo": "M.2", "consumo": 7}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>,<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <CARACTER><STRING> | <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

GABINETES = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "NZXT H510 (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Corsair Carbide 275R (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Cooler Master Q300L (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Thermaltake Versa H15 (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Lian Li PC-O11 Dynamic (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Fractal Design Meshify C (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Phanteks Eclipse P400A (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "NZXT H7 Flow (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Corsair 4000D Airflow (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "DeepCool MATREXX 55 (ATX)": "ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Asus Prime AP201 (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Fractal Design Pop Mini Air (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "SilverStone FARA H1M (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Aerocool Trinity Mini (Micro-ATX)": "Micro-ATX",
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    "Cooler Master NR200P (Mini-ITX)": "Mini-ITX"
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

}
<EXPRESION> ::= }

FUENTES_PODER = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "Corsair CX650M 650W 80 Plus Bronze": 650,
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Generica 400W": 400, "EVGA 500W 80+": 500, "Seasonic Focus 750W": 750, 
<EXPRESION> ::= <PAR>,<PAR>,<PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Corsair RM850x": 850, "Corsair HX1200": 1200, "EVGA SuperNOVA 1000W": 1000, 
<EXPRESION> ::= <PAR>,<PAR>,<PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Thermaltake 850W": 850, "CM MWE 750W": 750, "XPG Core Reactor 650W": 650, 
<EXPRESION> ::= <PAR>,<PAR>,<PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Gigabyte 550W": 550, "Aerocool 500W": 500, "Acteck 500W": 500, 
<EXPRESION> ::= <PAR>,<PAR>,<PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Be Quiet! 1000W": 1000, "ASUS ROG 1200W": 1200
<EXPRESION> ::= <PAR>,<PAR>
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

DISIPADORES = {
<EXPRESION> ::= <VARIABLE><ASIGNACION>{
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    "Disipador de stock (Incluido)": {"consumo": 0},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Cooler Master Hyper 212 RGB (Aire)": {"consumo": 5},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "DeepCool AK400 (Aire)": {"consumo": 5},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Noctua NH-D15 (Aire)": {"consumo": 8},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "NZXT Kraken X63 280mm (Líquido)": {"consumo": 15},
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    "Corsair iCUE H150i Elite 360mm (Líquido)": {"consumo": 20}
<EXPRESION> ::= <PAR>
<PAR> ::= <CLAVE>:<DICCIONARIO>
<CLAVE> ::= <CARACTER><STRING>
<DICCIONARIO> ::= {<PAR>}
<PAR> ::= <CLAVE>:<VALOR>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

}
<EXPRESION> ::= }

def procesar_diagnostico():
<EXPRESION> ::= <P,R><FUNCION>():
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

    cpu_sel = combo_cpu.get(); mobo_sel = combo_mobo.get(); ram_sel = combo_ram.get()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>();<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>();<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

    gpu_sel = combo_gpu.get(); alma_sel = combo_alma.get(); gabi_sel = combo_gabi.get()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>();<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>();<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

    fuente_sel = combo_fuente.get(); cooler_sel = combo_cooler.get()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>();<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

    socket_cpu = PROCESADORES[cpu_sel]["socket"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    graficos_cpu = PROCESADORES[cpu_sel]["graficos"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    socket_mobo = TARJETAS_MADRES[mobo_sel]["socket"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    ram_mobo = TARJETAS_MADRES[mobo_sel]["ram"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    forma_mobo = TARJETAS_MADRES[mobo_sel]["forma"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    puertos_m2_mobo = TARJETAS_MADRES[mobo_sel]["puertos_m2"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    tipo_ram = MEMORIAS_RAM[ram_sel]["ram"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    tipo_alma = ALMACENAMIENTO[alma_sel]["tipo"]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>][<CLAVE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    soporte_gabi = GABINETES[gabi_sel]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    capacidad_fuente = FUENTES_PODER[fuente_sel]
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>[<VARIABLE>]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    # Cálculo de consumo total incluyendo el disipador
    consumo_total = (PROCESADORES[cpu_sel]["consumo"] + TARJETAS_MADRES[mobo_sel]["consumo"] + 
                     MEMORIAS_RAM[ram_sel]["consumo"] + TARJETAS_GRAFICAS[gpu_sel]["consumo"] + 
                     ALMACENAMIENTO[alma_sel]["consumo"] + DISIPADORES[cooler_sel]["consumo"] + 50)
<EXPRESION> ::= <VARIABLE><ASIGNACION>(<VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><VARIABLE>[<VARIABLE>][<CLAVE>]<O,A><NUMERO><INTEGER><DIGITO>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CLAVE> ::= <CARACTER><STRING>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<O,A> ::= + | - | * | / | % | // | **
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    # 20% de margen de seguridad
    margen_seguro = consumo_total * 1.2
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE><O,A><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<O,A> ::= + | - | * | / | % | // | **
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    detalles = []
<EXPRESION> ::= <VARIABLE><ASIGNACION>[]
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

    compatible = True
<EXPRESION> ::= <VARIABLE><ASIGNACION><BOOLEANO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    # Validación 1: Socket
    if socket_cpu == socket_mobo: detalles.append(f"✓ Socket Compatible ({socket_cpu})")
<EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}")
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    else: detalles.append(f"✗ Socket Incompatible: CPU usa {socket_cpu}, Placa usa {socket_mobo}"); compatible = False
<EXPRESION> ::= <P,R>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>{<VARIABLE>}");<VARIABLE><ASIGNACION><BOOLEANO>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    # Validación 2: Memoria RAM
    if ram_mobo == tipo_ram: detalles.append(f"✓ Memoria RAM Compatible ({tipo_ram})") 
<EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}")
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    else: detalles.append(f"✗ Memoria Incompatible: Placa soporta {ram_mobo}, elegiste {tipo_ram}"); compatible = False
<EXPRESION> ::= <P,R>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>{<VARIABLE>}");<VARIABLE><ASIGNACION><BOOLEANO>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    # Validación 3: Gabinetes (Jerarquía matemática)
    jerarquia_tamaño = {"Mini-ITX": 1, "Micro-ATX": 2, "ATX": 3}
<EXPRESION> ::= <VARIABLE><ASIGNACION>{<PAR>,<PAR>,<PAR>}
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<PAR> ::= <CLAVE>:<VALOR>
<CLAVE> ::= <CARACTER><STRING>
<VALOR> ::= <NUMERO><INTEGER><DIGITO>
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    if jerarquia_tamaño[forma_mobo] > jerarquia_tamaño[soporte_gabi]:
<EXPRESION> ::= <P,R><VARIABLE>[<VARIABLE>]<O,R><VARIABLE>[<VARIABLE>]:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=

        detalles.append(f"✗ Espacio Insuficiente: Placa {forma_mobo} no entra en gabinete {soporte_gabi}"); compatible = False
<EXPRESION> ::= <VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>{<VARIABLE>}");<VARIABLE><ASIGNACION><BOOLEANO>
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    else:
<EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

        detalles.append(f"✓ Formato de Gabinete Correcto ({forma_mobo} en {soporte_gabi})")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>{<VARIABLE>}")
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    # Validación 4: Almacenamiento
    if tipo_alma == "M.2" and puertos_m2_mobo == 0: detalles.append(f"✗ Almacenamiento Incompatible: La placa no tiene puertos M.2 NVMe"); compatible = False
<EXPRESION> ::= <P,R><VARIABLE><O,R><CARACTER><STRING><O,L><VARIABLE><O,R><NUMERO><INTEGER><DIGITO>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>");<VARIABLE><ASIGNACION><BOOLEANO>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<O,L> ::= and | or | not
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    else: detalles.append(f"✓ Almacenamiento Compatible ({tipo_alma})")
<EXPRESION> ::= <P,R>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<VARIABLE>}")
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    # Validación 5: Gráficos Integrados
    if gpu_sel == "Sin Gráfica Dedicada (Usar integrados)":
<EXPRESION> ::= <P,R><VARIABLE><O,R><CARACTER><STRING>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

        if not graficos_cpu:
<EXPRESION> ::= <P,R><O,L><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,L> ::= and | or | not

            detalles.append(f"✗ Pantalla Negra: El procesador no tiene gráficos integrados. Requiere GPU dedicada."); compatible = False
<EXPRESION> ::= <VARIABLE>.<FUNCION>(f"<CARACTER><STRING>");<VARIABLE><ASIGNACION><BOOLEANO>
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

        else:
<EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

            detalles.append(f"✓ Video Compatible (Se usarán gráficos integrados del procesador)")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(f"<CARACTER><STRING>")
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    else:
<EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

        detalles.append(f"✓ Video Compatible (Se usará tarjeta gráfica dedicada)")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(f"<CARACTER><STRING>")
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    # Validación 6: Fuente de Poder (Con margen del 20%) - FIX DE REDONDEO APLICADO
    if capacidad_fuente >= margen_seguro: detalles.append(f"✓ Potencia Segura (Demanda + Margen: ~{round(margen_seguro)}W | Fuente: {capacidad_fuente}W)")
<EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<FUNCION>(<VARIABLE>)}<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>")
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    else: detalles.append(f"✗ Riesgo de Energía: Requiere ~{round(margen_seguro)}W para ser seguro, tu fuente da {capacidad_fuente}W"); compatible = False
<EXPRESION> ::= <P,R>:<VARIABLE>.<FUNCION>(f"<CARACTER><STRING>{<FUNCION>(<VARIABLE>)}<CARACTER><STRING>{<VARIABLE>}<CARACTER><STRING>");<VARIABLE><ASIGNACION><BOOLEANO>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<BOOLEANO> ::= True | False

    lbl_detalles.config(text="\n".join(detalles), fg="green" if compatible else "red")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><CARACTER><STRING>.<FUNCION>(<VARIABLE>),<VARIABLE><ASIGNACION><CARACTER><STRING><P,R><VARIABLE><P,R><CARACTER><STRING>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

    lbl_status.config(text="RESULTADO: ¡ARMADO VIABLE!" if compatible else "RESULTADO: COMPONENTES INCOMPATIBLES", fg="green" if compatible else "red")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><CARACTER><STRING><P,R><VARIABLE><P,R><CARACTER><STRING>,<VARIABLE><ASIGNACION><CARACTER><STRING><P,R><VARIABLE><P,R><CARACTER><STRING>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

ventana = tk.Tk()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

ventana.title("Simulador Completo de Hardware")
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

ventana.geometry("700x950"); ventana.resizable(False, False)
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<CARACTER><STRING>);<VARIABLE>.<FUNCION>(<BOOLEANO>,<BOOLEANO>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<BOOLEANO> ::= True | False

tk.Label(ventana, text="Validador Completo de PC", font=("Arial", 14, "bold")).pack(pady=10)
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE><ASIGNACION><CARACTER><STRING>,<VARIABLE><ASIGNACION>(<CARACTER><STRING>,<NUMERO><INTEGER><DIGITO>,<CARACTER><STRING>)).<FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

def crear_menu(texto, variable, diccionario):
<EXPRESION> ::= <P,R><FUNCION>(<VARIABLE>,<VARIABLE>,<VARIABLE>):
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu

    tk.Label(ventana, text=texto, font=("Arial", 10, "bold")).pack()
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE><ASIGNACION><VARIABLE>,<VARIABLE><ASIGNACION>(<CARACTER><STRING>,<NUMERO><INTEGER><DIGITO>,<CARACTER><STRING>)).<FUNCION>()
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    variable.set(list(diccionario.keys())[0]); menu = tk.OptionMenu(ventana, variable, *diccionario.keys()); menu.config(width=70); menu.pack(pady=4)
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<FUNCION>(<VARIABLE>.<FUNCION>())[<NUMERO><INTEGER><DIGITO>]);<VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE>,*<VARIABLE>.<FUNCION>());<VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>);<VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

combo_cpu = tk.StringVar(ventana); crear_menu("1. Procesador (CPU):", combo_cpu, PROCESADORES)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_mobo = tk.StringVar(ventana); crear_menu("2. Tarjeta Madre:", combo_mobo, TARJETAS_MADRES)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_ram = tk.StringVar(ventana); crear_menu("3. Memoria RAM:", combo_ram, MEMORIAS_RAM)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_gpu = tk.StringVar(ventana); crear_menu("4. Tarjeta Gráfica (GPU):", combo_gpu, TARJETAS_GRAFICAS)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_alma = tk.StringVar(ventana); crear_menu("5. Almacenamiento Principal:", combo_alma, ALMACENAMIENTO)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_cooler = tk.StringVar(ventana); crear_menu("6. Disipador de Calor:", combo_cooler, DISIPADORES)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_gabi = tk.StringVar(ventana); crear_menu("7. Gabinete:", combo_gabi, GABINETES)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

combo_fuente = tk.StringVar(ventana); crear_menu("8. Fuente de Poder:", combo_fuente, FUENTES_PODER)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>);<FUNCION>(<CARACTER><STRING>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

btn_validar = tk.Button(ventana, text="Verificar Compatibilidad Total", command=procesar_diagnostico, font=("Arial", 11, "bold"))
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE><ASIGNACION><CARACTER><STRING>,<VARIABLE><ASIGNACION><FUNCION>,<VARIABLE><ASIGNACION>(<CARACTER><STRING>,<NUMERO><INTEGER><DIGITO>,<CARACTER><STRING>))
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

btn_validar.pack(pady=15)
<EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>)
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

lbl_status = tk.Label(ventana, text="RESULTADO: Esperando componentes...", font=("Arial", 12, "bold")); lbl_status.pack()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE><ASIGNACION><CARACTER><STRING>,<VARIABLE><ASIGNACION>(<CARACTER><STRING>,<NUMERO><INTEGER><DIGITO>,<CARACTER><STRING>));<VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

lbl_detalles = tk.Label(ventana, text="", font=("Arial", 10), justify="left"); lbl_detalles.pack(pady=10)
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>(<VARIABLE>,<VARIABLE><ASIGNACION><CARACTER><STRING>,<VARIABLE><ASIGNACION>(<CARACTER><STRING>,<NUMERO><INTEGER><DIGITO>),<VARIABLE><ASIGNACION><CARACTER><STRING>);<VARIABLE>.<FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

ventana.mainloop()
<EXPRESION> ::= <VARIABLE>.<FUNCION>()
<FUNCION> ::= Tk | Label | OptionMenu | StringVar | Button | pack | config | get |
              set | list | keys | round | join | mainloop | geometry | resizable |
              title | procesar_diagnostico | crear_menu
