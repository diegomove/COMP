# Interpret Mini Forth

`Mini Forth` és un llenguatge de programació imperatiu, sense tipus explícits i basat fonamentalment en l'estructura de dades **Stack**.

A diferència dels llenguatges convencionals, aquest LP es basa al voltant de la construcció i posicions dels elements sobre la pila principal. Totes les operacions i comparacions es duran a terme sobre aquesta estructura.

## Especificació:

### Tipus de dades i Estructures de dades:

L'intèrpret `Mini Forth` treballa amb un únic tipus de dada: els **nombres enters**. Els booleans no existeixen com a tipus independent, sinó que se segueix la filosofia de baix nivell i l'estàndard Forth:

* `0` s'interpreta com a `Fals`.
* Qualsevol altre valor (per convenció `-1` en les nostres operacions lògiques) s'interpreta com a `Cert`.

L'única estructura de dades existent és **La Pila**. No hi ha variables globals ni locals explícites més enllà de les definicions de funcions. Tot resultat es diposita al cim llest per ser consumit per la següent instrucció. Això elimina errors de tipat i simplifica dràsticament l'estat del programa.

### Instruccions:

El llenguatge utilitza la **Notació Polonesa Inversa (RPN)**. Això vol dir que primer introduïm els operands i després l'operador (ex: `3 4 +` en lloc de `3 + 4`). A més, compta amb un sistema robust d'excepcions per frenar programes invàlids com divisions per zero o accessos a piles buides sense fer que l'intèrpret es quedi penjat.

#### Condicionals
Tenim una estructura de control clara i definida gràcies a l'ús d'una gramàtica estructurada. En lloc de salts de memòria caòtics, utilitzem blocs delimitats que permeten avaluar condicions de manera neta consumint el valor al cim de la pila. Tenim dues opcions:

- ```condició if codi_cert else codi_fals endif```

- ```condició if codi_cert endif``` (El bloc else és opcional)

#### Recursivitat i Iteració
`Mini Forth` té **recursivitat** com a mecanisme principal d'iteració, prescindint de bucles iteratius clàssics (`do-loop` o `while`) per mantenir el nucli del llenguatge minimalista i elegant.

Mitjançant la instrucció `recurse` una funció pot cridar-se a si mateixa. Gràcies a l'arquitectura de l'intèrpret el context es gestiona automàticament permetent definir algorismes complexos com el factorial, fibonacci o el MCD que veurem implementats a continuació.

#### Operadors i manipulació de la pila
L'intèrpret utilitza els següents operadors:

* **Aritmètica:** `+`, `-`, `*`, `/`, `mod`
* **Lògica i Relacional:** `=`, `<>`, `<`, `>`, `and`, `or`, `not` 
* **Manipulació de Pila:** Implementades tant les operacions simples com les dobles:
    * `dup` / `2dup` (Duplicar elements)
    * `drop` / `2drop` (Eliminar elements)
    * `swap` / `2swap` (Intercanviar elements)
    * `over` / `2over` (Copiar l'element profund al cim)
    * `rot` (Rotació de tres elements)

### Exemples de Codi

A continuació exemplifico algunes funcions que he creat per demostrar la gramàtica del llenguatge:

```forth
# Màxim Comú Divisor (Algorisme d'Euclides)
# Utilitza la recursivitat i la pila per evitar variables temporals.
# Lògica: Si a > b, fem (a-b, b). Si no, (a, b-a). Repetim.

: gcd 
  2dup = if     ( Cas base: són iguals )
    drop        ( Eliminem un, deixem el resultat )
  else 
    2dup < if   ( Si a < b )
      swap      ( Posem el gran primer )
    endif
    over -      ( Restem el petit al gran: a b -> a b-a )
    recurse     ( Cridem de nou a la funció )
  endif 
;

60 24 gcd .

Out: 12

# Funció Signe
# Retorna 1 si positiu, -1 si negatiu, 0 si zero.
# Demostració de condicionals aniuats (nested ifs).

: signo 
  dup 0 < if 
    drop -1 
  else 
    0 > if 1 else 0 endif 
  endif ;

-5 signo .

Out: -1

# Manipulació complexa
# Intercanviar dos parells de nombres al cim de la pila utilitzant 2swap
# Estat inicial: 1 2 3 4
# Estat final esperat: 3 4 1 2

1 2 3 4 2swap .s

Out: [3, 4, 1, 2]
```
### Conclusió

En definitiva, desenvolupar aquest intèrpret de **Mini Forth** ha estat una experiència clau per entendre com funciona un llenguatge de programació per sota. Passar de la teoria d'ANTLR a la pràctica d'un *runtime* real en Python m'ha fet valorar la importància d'una bona estructura (AST) i una gestió d'errors neta. Vull destacar que he utilitzat autopep8 i pycodestyle per forçar possibles errors de format de PEP8.

Em quedo també amb la satisfacció d'haver creat un petit llenguatge funcional capaç de resoldre problemes algorítmics reals.