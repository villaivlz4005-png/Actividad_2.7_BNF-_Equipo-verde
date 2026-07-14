# -*- coding: utf-8 -*-
"""
@author: Said
"""

def calcular_descuento(edad, total_compra, es_estudiante):
<EXPRESION> ::= <P,R><FUNCION>(<VARIABLE>,<VARIABLE>,<VARIABLE>):
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper

    if edad < 12 or edad > 120:
<EXPRESION> ::= <P,R><VARIABLE><O,R><NUMERO><INTEGER><DIGITO><O,L><VARIABLE><O,R><NUMERO><INTEGER><DIGITO>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<O,L> ::= and | or | not
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

        return "Datos inválidos: La edad no es congruente para una compra."
<EXPRESION> ::= <P,R><CARACTER><STRING>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>
    
    
    if total_compra <= 0:
<EXPRESION> ::= <P,R><VARIABLE><O,R><DIGITO>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

        return "Datos inválidos: El total de compra debe ser mayor a $0."
<EXPRESION> ::= <P,R><CARACTER><STRING>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    
    desc_edad = 0.15 if edad >= 60 else 0.0
<EXPRESION> ::= <VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO><P,R><VARIABLE><O,R><NUMERO><INTEGER><DIGITO><P,R><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    desc_estudiante = 0.10 if es_estudiante else 0.0
<EXPRESION> ::= <VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO><P,R><VARIABLE><P,R><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    desc_volumen = 0.05 if total_compra >= 1000 else 0.0
<EXPRESION> ::= <VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO><P,R><VARIABLE><O,R><NUMERO><INTEGER><DIGITO><P,R><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    descuento_final = max(desc_edad, desc_estudiante, desc_volumen)
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<VARIABLE>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper

    
    return round(total_compra * (1 - descuento_final), 2)
<EXPRESION> ::= <P,R><FUNCION>(<VARIABLE><O,A>(<DIGITO><O,A><VARIABLE>),<DIGITO>)
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<O,A> ::= + | - | * | / | % | // | **
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9





while True:
<EXPRESION> ::= <P,R><BOOLEANO>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<BOOLEANO> ::= True | False

    entrada_edad = input("Edad: ").strip()
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<CARACTER><STRING>).<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    if not entrada_edad:
<EXPRESION> ::= <P,R><O,L><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,L> ::= and | or | not

        print("Error: El campo de edad no puede estar vacío.")
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

        continue
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

    try:
<EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

        
        if "." in entrada_edad:
<EXPRESION> ::= <P,R><CARACTER><STRING><P,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

            edad = -1  
<EXPRESION> ::= <VARIABLE><ASIGNACION><SIGNO><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<SIGNO> ::= + | -
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

            break
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

        edad = int(entrada_edad)
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper

        break
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

    except ValueError:
<EXPRESION> ::= <P,R><FUNCION>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= ValueError | TypeError | KeyError | IndexError

        print("Error: Por favor, ingresa un número entero para la edad.")
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>


while True:
<EXPRESION> ::= <P,R><BOOLEANO>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<BOOLEANO> ::= True | False

    
    entrada_total = input("Total de compra: ").strip().replace('$', '')
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<CARACTER><STRING>).<FUNCION>().<FUNCION>(<CARACTER><STRING>,<CARACTER><STRING>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

    if not entrada_total:
<EXPRESION> ::= <P,R><O,L><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,L> ::= and | or | not

        print("Error: El campo de total de compra no puede estar vacío.")
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

        continue
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

    try:
<EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

        total = float(entrada_total)
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper

        break
<EXPRESION> ::= <P,R>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

    except ValueError:
<EXPRESION> ::= <P,R><FUNCION>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= ValueError | TypeError | KeyError | IndexError

        print("Error: Por favor, ingresa un número válido para el total de compra.")
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

entrada_estudiante = input("¿Es estudiante? (S/N): ").strip().upper()
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<CARACTER><STRING>).<FUNCION>().<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

estudiante = entrada_estudiante == "S" or entrada_estudiante == "SI"
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE><O,R><CARACTER><STRING><O,L><VARIABLE><O,R><CARACTER><STRING>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<O,R> ::= == | != | < | > | <= | >=
<O,L> ::= and | or | not
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>




resultado = calcular_descuento(edad, total, estudiante)
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<VARIABLE>,<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper

print("\n--- TICKET ---")
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>

print("Resultado:", resultado)
<EXPRESION> ::= <FUNCION>(<CARACTER><STRING>,<VARIABLE>)
<FUNCION> ::= calcular_descuento | input | print | int | float | round | max |
              strip | replace | upper
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>