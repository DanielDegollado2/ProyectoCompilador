import ply.lex as lex

reserved = {
    'int' : 'INT',
    'float' : 'FLOAT',
    'bool' : 'BOOL',
    'double' : 'DOUBLE',
    'string': 'STRING',
    'char' : 'CHAR',
    'write' : 'WRITE',
    'while' : 'WHILE',
    'for' : 'FOR',
    'if' : 'IF',
    'else' : 'ELSE',
    'program' : 'PROGRAM',
    'main': 'MAIN',
}

tokens = [
    'IDENT','INTNUMBER','FLOATNUMBER','INTNEGATIVENUMBER','FLOATNEGATIVENUMBER','BOOLVALUE', 'DOUBLENUMBER', 'DOUBLENEGATIVENUMBER', 
    'PLUS','MINUS','TIMES','DIVIDE','ASSIGN',
    'LPAREN','RPAREN','LKEY','RKEY', 'LESS', 'GREATER', 'DIFFERENT','PLUSPLUS', 'MINUSMINUS', 'SEMICOLON', 'EQUALTO', 'COMMA', 'STRINGCHAIN', 'EQGREATER', 'EQLESS', 'OR', 'AND'
    ] + list(reserved.values())


# Tokens

t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_ASSIGN  = r'='
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_LKEY  = r'\{'
t_RKEY  = r'\}'
t_EQGREATER = r'>='
t_EQLESS = r'<='
t_LESS = r'\<'
t_GREATER = r'\>'
t_DIFFERENT = r'!='
t_PLUSPLUS = r'\+\+'
t_MINUSMINUS = r'\-\-'
t_SEMICOLON = r'\;'
t_EQUALTO = r'=='
t_COMMA = r','
t_OR = r'\|\|'
t_AND = r'&&'

def t_FLOATNEGATIVENUMBER(t):
    r'-\d+\.\d+f'
    try:
        t.value = float(t.value.replace('f', '').replace('-', ''))
    except ValueError:
        print("Float value too large %s" % t.value)
        t.value = 0
    return t

def t_DOUBLENEGATIVENUMBER(t):
    r'-\d+\.\d+'
    try:
        t.value = float(t.value.replace('-', ''))
    except ValueError:
        print("Double value too large %s" % t.value)
        t.value = 0
    return t

def t_INTNEGATIVENUMBER(t):
    r'-\d+'
    try:
        t.value = int(t.value.replace('-', ''))
    except ValueError:
        print("Float value too large %s" % t.value)
        t.value = 0
    return t

def t_FLOATNUMBER(t):
    r'\d+\.\d+f'
    try:
        t.value = float(t.value.replace('f', ''))
    except ValueError:
        print("Float value too large %s" % t.value)
        t.value = 0
    return t

def t_DOUBLENUMBER(t):
    r'\d+\.\d+'
    try:
        t.value = float(t.value)
    except ValueError:
        print("Double value too large %s" % t.value)
        t.value = 0
    return t

def t_INTNUMBER(t):
    r'\d+'
    try:
        t.value = int(t.value)
    except ValueError:
        print("Integer value too large %s" % t.value)
        t.value = 0
    return t

def t_BOOLVALUE(t):
    r'\b(true|false)\b'
    if t.value == "true":
        t.value = "True"
    elif t.value == "false":
        t.value = "False"
    t.value = eval(t.value)
    return t

def t_STRINGCHAIN(t):
    r'"[^"]*"'
    t.value = bytes(t.value[1:-1], "utf-8").decode("unicode_escape")
    return t

def t_CHAR(t):
    r"'[a-zA-Z0-9]*'"
    t.value = bytes(t.value[1:-1], "utf-8").decode("unicode_escape")
    if len(t.value) > 1 :
        print("error : Too many characters in character literal")
        exit()
    else: 
        return t

t_ignore = " \t"

def t_IDENT(t):
     r'[a-zA-Z_][a-zA-Z_0-9]*'
     t.type = reserved.get(t.value.lower(),'IDENT')   
     return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += t.value.count("\n")

def find_column(input, token):
    line_start = input.rfind('\n', 0, token.lexpos) + 1
    return (token.lexpos - line_start) + 1
    
def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)
    
# Build the lexer
lexer = lex.lex()