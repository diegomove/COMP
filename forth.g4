grammar forth;

root : execution* EOF ;

execution
    : definition
    | statement
    ;

definition : COLON ID statement* SEMI ;

statement
    : IF thenBlock+=statement* (ELSE elseBlock+=statement*)? ENDIF  # IfStmt
    | ID                                                            # Word
    | NUMBER                                                        # Number
    ;

COLON  : ':' ;
SEMI   : ';' ;
IF     : 'if' ;
ELSE   : 'else' ;
ENDIF  : 'endif' ;

NUMBER : '-'? [0-9]+ ;
ID     : [a-zA-Z0-9_<>+\-*/.%=]+ ; 

WS     : [ \t\r\n]+ -> skip ;
COMMENT : '(' ~')'* ')' -> skip ;