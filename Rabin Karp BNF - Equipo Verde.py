# -*- coding: utf-8 -*-
"""

@author: Said
"""

import random
<EXPRESION> ::= <P,R> <LIBRERIA>
<P,R> ::= False | None | True | and | as | assert | async | await |
                break | class | continue | def | del | elif | else |
                except | finally | for | from | global | if | import |
                in | is | lambda | match | case | nonlocal | not | or |
                pass | raise | return | try | while | with | yield
<LIBRERIA> ::= abc | argparse | array | ast | asyncio | base64 | bisect |
               calendar | collections | concurrent | contextlib | copy |
               csv | ctypes | datetime | decimal | difflib | email |
               enum | functools | gc | hashlib | heapq | html | http |
               importlib | inspect | io | itertools | json | logging |
               math | multiprocessing | os | pathlib | pickle | platform |
               pprint | queue | random | re | secrets | shutil | socket |
               sqlite3 | statistics | string | subprocess | sys | tempfile |
               threading | time | tkinter | traceback | typing | unittest |
               urllib | uuid | warnings | weakref | xml | zipfile
 
def es_primo(n):
<EXPRESION> ::= <P,R><FUNCION>|(<EXPRESION>)|<VARIABLE><STRING>::= <CARACTER><STRING> <STRING>:==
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
  
  """
  Verifica si un número es primo.
 
  Args:
      n: El número a verificar.
 
  Returns:
      True si n es primo, False en caso contrario.
  """
 
  if n <= 1:
    <EXPRESION> ::= <P,R><VARIABLE><O,R><NUMERO><INTEGER><DIGITO>::= 
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    return False
    <EXPRESION> ::= <P,R><BOOLEANO>
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <BOOLEANO> ::= True | False

  if n <= 3:
  <EXPRESION> ::= <P,R><VARIABLE><O,R><NUMERO><INTEGER><DIGITO>::= 
  <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    return True
   <EXPRESION> ::= <P,R><BOOLEANO>
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <BOOLEANO> ::= True | False

  if n % 2 == 0 or n % 3 == 0:
  <EXPRESION> ::= <P,R><VARIABLE><O,A><NUMERO><INTEGER><DIGITO><O,R><NUMERO><INTEGER><DIGITO><P,R><VARIABLE><O,A><NUMERO><INTEGER><DIGITO><O,R><NUMERO><INTEGER><DIGITO>
  <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
  <O,A> ::= + | - | * | / | % | // | **
  <O,R> ::= == | != | < | > | <= | >=
  <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
    return False
    <EXPRESION> ::= <P,R><BOOLEANO>
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <BOOLEANO> ::= True | False
 
  i = 5
  <EXPRESION>::= <VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>
  <ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
  <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

  while i * i <= n:
  <EXPRESION> ::= <P,R><VARIABLE><O,A><VARIABLE><O,R><VARIABLE>
  <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
  <O,A> ::= + | - | * | / | % | // | **
  <O,R> ::= == | != | < | > | <= | >=

    if n % i == 0 or n % (i + 2) == 0:
      <EXPRESION> ::= <P,R><VARIABLE><O,A><VARIABLE><O,R><NUMERO><INTEGER><DIGITO><O,L><VARIABLE><O,A>(<VARIABLE><O,A><NUMERO><INTEGER><DIGITO>)<O,R><NUMERO><INTEGER><DIGITO>
      <O,L> ::= and | or | not
      <O,A> ::= + | - | * | / | % | // | **
      <O,R> ::= == | != | < | > | <= | >=
      <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

      return False
      <EXPRESION> ::= <P,R><BOOLEANO>
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <BOOLEANO> ::= True | False

    i += 6
    <EXPRESION>::= <VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>
    <ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
    <DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

  return True
    <EXPRESION> ::= <P,R><BOOLEANO>
    <P,R> ::= False | None | True | and | as | assert | async | await | break |
                class | continue | def | del | elif | else | except | finally |
                for | from | global | if | import | in | is | lambda | match |
                case | nonlocal | not | or | pass | raise | return | try |
                while | with | yield
    <BOOLEANO> ::= True | False
 
def generar_primo_pseudoaleatorio(inicio=1, fin=100000):
<EXPRESION> ::= <P,R><FUNCION>(<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>,<VARIABLE><ASIGNACION><NUMERO><INTEGER><DIGITO>):
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= es_primo | generar_primo_pseudoaleatorio | rabin_karp
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

  """
  Genera un número primo pseudoaleatorio dentro del rango especificado.
 
  Args:
      inicio: El límite inferior del rango (inclusive).
      fin: El límite superior del rango (inclusive).
 
  Returns:
      Un número primo pseudoaleatorio dentro del rango, o None si no se encuentra ninguno.
  """
 
  while True:
  <EXPRESION> ::= <P,R><BOOLEANO>
  <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
  <BOOLEANO> ::= True | False

    candidato = random.randint(inicio, fin)
<EXPRESION> ::= <VARIABLE><ASIGNACION><LIBRERIA>.<FUNCION>(<VARIABLE><CARACTER><STRING>::=<CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING>,<VARIABLE><CARACTER><STRING>::=<CARACTER><STRING><CARACTER><STRING><CARACTER><STRING>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<LIBRERIA> ::= abc | argparse | array | ast | asyncio | base64 | bisect |
               calendar | collections | concurrent | contextlib | copy |
               csv | ctypes | datetime | decimal | difflib | email |
               enum | functools | gc | hashlib | heapq | html | http |
               importlib | inspect | io | itertools | json | logging |
               math | multiprocessing | os | pathlib | pickle | platform |
               pprint | queue | random | re | secrets | shutil | socket |
               sqlite3 | statistics | string | subprocess | sys | tempfile |
               threading | time | tkinter | traceback | typing | unittest |
               urllib | uuid | warnings | weakref | xml | zipfile
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO> 

    if es_primo(candidato)
<EXPRESION> ::= <P,R><FUNCION>(<VARIABLE><CARACTER><STRING>::=<CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING>)
               urllib | uuid | warnings | weakref | xml | zipfile
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO> 
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
      return candidato
 
def rabin_karp(pattern, text):
   <EXPRESION>::= <P,R>|(<EXPRESION>)| <FUNCION> |(<EXPRESION>)| <VARIABLE> <VARIABLE> <STRING> ::= <CARACTER> <STRING><CARACTER>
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

  """
  Implementa el algoritmo Rabin-Karp para la búsqueda de cadenas.
 
  Args:
      pattern: La cadena de patrón a buscar en el texto.
      text: La cadena de texto en la que buscar.
 
  Returns:
      Una lista de índices donde se encuentra el patrón en el texto, o una lista vacía si no se encuentran coincidencias.
  """
 
   d = 256
  <EXPRESION>::= <VARIABLE> |(<EXPRESION>)<ASIGNACION><NUMERO>|<NUMERO>|::= <DIGITO> |<NUMERO><DIGITO>|<NUMERO><DIGITO> 
  <DIGITO>::= 0|1|2|3|4|5|6|7|8|9
 
  q = generar_primo_pseudoaleatorio()
 <EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACIÓN> <FUNCION>
  M = len(pattern)
<EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACION> <FUNCION> |(<EXPRESION>)| <VARIABLE> <STRING>::= <CARACTER><STRING>
<CARACTER><STRING> <CARACTER><STRING> <CARACTER><STRING> <CARACTER><STRING> <CARACTER><STRING> <CARACTER><STRING> 
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO> 
  N = len(text)
  <EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACION> <FUNCION> |(<EXPRESION>)| <VARIABLE> <STRING>::= <CARACTER><STRING>
<CARACTER><STRING> <CARACTER><STRING> <CARACTER><STRING> 
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO> 
 
  # Verificar si el patrón es más largo que el texto
  if M > N:
     <EXPRESION>::= <P,R> <VARIABLE> <OPERADOR> <VARIABLE>
      <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield  
    return []
     <EXPRESION>::= <P,R>
      <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
     
 
  h = pow(d, M - 1) % q
   <EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACION> <FUNCION> |(<EXPRESION>)| <VARIABLE><STRING> <VARIABLE><STRING> <OPERADOR><NUMERO><DIGITO> |(<EXPRESION>)|<OPERADOR><VARIABLE>::= <CARACTER><STRING>
   <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
    <O,A> ::= + | - | * | / | % | // | ** 
  p = 0 
  <EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACION><NUMERO><NUMERO>::=<DIGITO>
  <DIGITO>::= 0|1|2|3|4|5|6|7|8|9 
    t = 0
 <EXPRESION>::= <VARIABLE> |(<EXPRESION>)| <ASIGNACION><NUMERO><NUMERO>::=<DIGITO>
 <DIGITO>::= 0|1|2|3|4|5|6|7|8|9
  for i in range(M):
  <EXPRESION>::= <P,R> |(<EXPRESION>)|<VARIABLE> <P,R><P,R> |(<EXPRESION>)|<VARIABLE><STRING>
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
    p = (d * p + ord(pattern[i])) % q
 <EXPRESION>::=<VARIABLE> |(<EXPRESION>)|<ASIGNACION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><OPERADOR><VARIABLE><CARACTER><STRING><OPERADOR><FUNCION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><VARIABLE><CARACTER><STRING><OPERADOR><VARIABLE>
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
    <O,A> ::= + | - | * | / | % | // | **

  t = (d * t + ord(text[i])) % q
<EXPRESION>::=<VARIABLE> |(<EXPRESION>)|<ASIGNACION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><OPERADOR><VARIABLE><CARACTER><STRING><OPERADOR><FUNCION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><CARACTER><STRING><VARIABLE><CARACTER><STRING><OPERADOR><VARIABLE>
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
  <O,A> ::= + | - | * | / | % | // | **
 
  occurrences = []
  <EXPRESION> ::= <VARIABLE><ASIGNACION><LISTA>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<LISTA> ::= [ ] | [<ELEMENTOS>]

  ultimo_indice_ocupado = -1
  <EXPRESION> ::= <VARIABLE><ASIGNACION><SIGNO><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<SIGNO> ::= + | -
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
 
  for i in range(N - M + 1):
    <EXPRESION> ::= <P,R><VARIABLE><P,R><FUNCION>(<VARIABLE><O,A><VARIABLE><O,A><NUMERO><INTEGER><DIGITO>):
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<FUNCION> ::= range | len | ord | pow | input | print
<O,A> ::= + | - | * | / | % | // | **
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

    if p == t:
  <EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=

      if pattern == text[i : i + M]:
  <EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<O,A> ::= + | - | * | / | % | // | **

        if i > ultimo_indice_ocupado:
    <EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=

          occurrences.append(i)
          <EXPRESION> ::= <VARIABLE>.<FUNCION>(<VARIABLE>)
          <FUNCION> ::= append | lower | randint | range | len | ord | pow | input | print

          ultimo_indice_ocupado = i + M - 1
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE><O,A><VARIABLE><O,A><NUMERO><INTEGER><DIGITO>
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<O,A> ::= + | - | * | / | % | // | **
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9
 
    if i < N - M:
    <EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE><O,A><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<O,A> ::= + | - | * | / | % | // | **
    
      <EXPRESION> ::= <P,R><VARIABLE><O,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=

      t = (d * (t - ord(text[i]) * h) + ord(text[i + M])) % q
      <EXPRESION>::=<VARIABLE> |(<EXPRESION>)|<ASIGNACION>|(<EXPRESION>)|<VARIABLE><O,A>|(<EXPRESION>)|<VARIABLE><O,A><FUNCION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><O,A><VARIABLE><O,A><FUNCION>|(<EXPRESION>)|<VARIABLE><CARACTER><STRING><O,A><VARIABLE>|(<EXPRESION>)|<VARIABLE>
  <CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
  <O,A> ::= + | - | * | / | % | // | **
  <FUNCION> ::= ord | len | pow | range | input | print
 
      if t < 0:
        <P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
<O,R> ::= == | != | < | > | <= | >=
<DIGITO> ::= 0|1|2|3|4|5|6|7|8|9

        t += q
        <EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>
        <ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=

  return occurrences
  <EXPRESION> ::= <P,R><VARIABLE>
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield
 
# Obtener la entrada del usuario
pattern_original = input("Ingresa el patrón a buscar: ")
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<CARACTER><STRING>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= input | print | range | len | ord | pow
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>

text_original = input("Ingresa el texto en el que buscar: ")
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= input | print | range | len | ord | pow

pattern_busqueda = pattern_original.lower()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= input | print | range | len | ord | pow

text_busqueda = text_original.lower()
<EXPRESION> ::= <VARIABLE><ASIGNACION><VARIABLE>.<FUNCION>()
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= input | print | range | len | ord | pow
 
# Realizar la búsqueda Rabin-Karp
result = rabin_karp(pattern_busqueda, text_busqueda)
<EXPRESION> ::= <VARIABLE><ASIGNACION><FUNCION>(<VARIABLE>,<VARIABLE>)
<ASIGNACION> ::= = | += | -= | *= | /= | %= | //= | **=
<FUNCION> ::= es_primo | generar_primo_pseudoaleatorio | rabin_karp
 
# Imprimir los resultados
if result:
  <EXPRESION> ::= <P,R><VARIABLE>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

  print(f"Patrón encontrado en los índices: {result}")
  <EXPRESION> ::= <FUNCION_INTERNA>(f"<CARACTER><STRING>{<VARIABLE>}")
<FUNCION_INTERNA> ::= print | input | lower | append | range | len | ord | pow
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>

else:
  <EXPRESION> ::= <P,R>:
<P,R> ::= False | None | True | and | as | assert | async | await | break |
          class | continue | def | del | elif | else | except | finally |
          for | from | global | if | import | in | is | lambda | match |
          case | nonlocal | not | or | pass | raise | return | try |
          while | with | yield

  print("Patrón no encontrado en el texto.")
  <EXPRESION> ::= <FUNCION>(<CARACTER><STRING>)
<FUNCION> ::= print | input | lower | append | range | len | ord | pow
<CARACTER> ::= A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z|
               a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z|
               0|1|2|3|4|5|6|7|8|9|
               !|"|#|$|%|&|'|(|)|*|+|,|-|.|/|:|;|<|=|>|?|@|
               [|\|]|^|_|`|{|||}|~|<ESPACIO>
<STRING> ::= <CARACTER><STRING> | <CARACTER>