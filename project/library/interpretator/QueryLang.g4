grammar QueryLang;

prog
    : stmt* EOF
    ;

stmt
    : bind
    | add
    | remove
    | declare
    ;

declare
    : LET VAR IS GRAPH
    ;

bind
    : LET VAR '=' expr
    ;

remove
    : REMOVE (VERTEX | EDGE | VERTICES) expr FROM VAR
    ;

add
    : ADD (VERTEX | EDGE) expr TO VAR
    ;

expr
    : NUM
    | CHAR
    | VAR
    | edge_expr
    | set_expr
    | regexp
    | select
    ;

set_expr
    : '[' expr (',' expr)* ']'
    ;

edge_expr
    : '(' expr ',' expr ',' expr ')'
    ;

regexp
    : '(' regexp ')'
    | regexp '^' num_range          // this looks a lot like exponention but <assoc=right> is not needed here
    | regexp '.' regexp
    | regexp '&' regexp
    | regexp '|' regexp
    | CHAR
    | VAR
    ;

num_range
    : '[' NUM '..' NUM? ']'
    ;

select
    : v_filter? v_filter? RETURN VAR (',' VAR)? WHERE VAR REACHABLE FROM VAR IN VAR BY expr
    ;

v_filter : FOR VAR IN expr;

// Lexer tokens

LET: 'let';
REMOVE: 'remove';
IS: 'is';
GRAPH: 'graph';
VERTEX: 'vertex';
EDGE: 'edge';
VERTICES: 'vertices';
FROM: 'from';
TO: 'to';
ADD: 'add';
FOR: 'for';
IN: 'in';
WHERE : 'where';
RETURN: 'return';
REACHABLE: 'reachable';
BY: 'by';


VAR
    : [a-z] [a-z0-9]*
    ;

NUM
    : '0'
    | ([1-9][0-9]*)
    ;

CHAR
    : '"' [a-z] '"'
    ;

// whitespace

WS
    :  [ \t\r\n\u000C]+ -> skip
    ;
