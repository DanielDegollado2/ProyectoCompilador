import ply.yacc as yacc

from lex import tokens
from instructions import *
from expressions import *

precedence = (
    ('nonassoc', 'LESS', 'GREATER', 'EQUALTO', 'DIFFERENT', 'EQGREATER', 'EQLESS'), 
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE')
)

#Program
def p_start(p):
    '''start : PROGRAM MAIN LKEY statement RKEY'''
    p[0] = p[4]

def p_statement_multiple(p):
    '''statement : statement instruction'''
    p[1].append(p[2])
    p[0] = p[1]

def p_statement_single(p):
    '''statement : instruction'''
    p[0] = [ p[1] ]

def p_instruction(p):
    '''instruction : declaration
                  | assignation
                  | write_func
                  | if_else_func
                  | if_func
                  | while_func
                  | for_func
                  | incr_decr'''
    p[0] = p[1]

# Declaracion
def p_declaration(p):
    '''declaration : type variable_list SEMICOLON'''
    if len(p[2]) == 1: 
        p[0] = DeclarationOne(p[2], p[1])
    elif len(p[2]) > 1: 
        p[0] = DeclarationMult(p[2], p[1])

def p_type(p):
    '''type : INT
            | FLOAT
            | BOOL
            | DOUBLE
            | STRING
            | CHAR'''
    p[0] = p[1]

def p_one_variable(p):
    '''variable_list : IDENT'''
    p[0] = [ p[1] ]

def p_mult_variable(p):
    '''variable_list : variable_list COMMA IDENT'''
    p[0] = p[1]
    p[0].append(p[3]) 

# Asignación
def p_assignation(p):
    '''assignation : IDENT ASSIGN expression SEMICOLON'''
    p[0] = Assignation(p[1], p[3])

# Asignación en función For
def p_assignation_for(p):
    '''assignation_for : IDENT ASSIGN expression '''
    p[0] = Assignation(p[1], p[3])

#Instruccion Write
def p_write(p):
    '''write_func : WRITE LPAREN expression RPAREN SEMICOLON'''
    p[0] = Write(p[3])

#Instruccion if else
def p_if_else(p):
    '''if_else_func : IF LPAREN expression RPAREN LKEY statement RKEY ELSE LKEY statement RKEY '''
    p[0] = IfElse(p[3], p[6], p[10])

#Instruccion if
def p_if(p):
    '''if_func : IF LPAREN expression RPAREN LKEY statement RKEY'''
    p[0] = If(p[3], p[6])

#Instruccion while
def p_while(p):
    '''while_func : WHILE LPAREN expression RPAREN LKEY statement RKEY'''
    p[0] = While(p[3], p[6])

#Instruccion for
def p_for(p):
    '''for_func : FOR LPAREN assignation_for SEMICOLON expression SEMICOLON incr_decr_for RPAREN LKEY statement RKEY'''
    p[0] = For(p[3], p[5], p[7], p[10])

#Incrementar o decrementar
def p_incr_decr(p):
    '''incr_decr : factor PLUSPLUS SEMICOLON
                 | factor MINUSMINUS SEMICOLON'''
    if p[2] == '++':
        p[0] = IncrDecrInstruction(p[1], INCR_DECR_OPERATION.INCREMENT)
    elif p[2] == '--':
        p[0] = IncrDecrInstruction(p[1], INCR_DECR_OPERATION.DECREMENT)

#Incrementar o decrementar en función For
def p_incr_decr_for(p):
    '''incr_decr_for : factor PLUSPLUS 
                     | factor MINUSMINUS '''
    if p[2] == '++':
        p[0] = IncrDecrInstruction(p[1], INCR_DECR_OPERATION.INCREMENT)
    elif p[2] == '--':
        p[0] = IncrDecrInstruction(p[1], INCR_DECR_OPERATION.DECREMENT)

#Expresiones
def p_expression(p):
    '''expression : expression OR relational
                  | expression AND relational '''
    if p[2] == '||':
        p[0] = LogicalExpression(p[1], p[3], LOGICAL_EXPRESSION_OPERATION.OR)
    elif p[2] == '&&':
        p[0] = LogicalExpression(p[1], p[3], LOGICAL_EXPRESSION_OPERATION.AND)
        
def p_expression_relational(p):
    '''expression : relational'''
    p[0] = p[1]

def p_relational(p):
    '''relational : relational GREATER additive
                  | relational LESS additive
                  | relational EQUALTO additive
                  | relational DIFFERENT additive
                  | relational EQGREATER additive
                  | relational EQLESS additive'''
  
    if p[2] == '>':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.GREATER)
    elif p[2] == '<':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.LESS)
    elif p[2] == '==':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.EQUALTO)
    elif p[2] == '!=':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.DIFFERENT)
    elif p[2] == '>=':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.EQGREATER)
    elif p[2] == '<=':
        p[0] = RelationalExpression(p[1], p[3], RELATIONAL_EXPRESSION_OPERATION.EQLESS)

def p_expression_add(p):
    '''relational : additive'''
    p[0] = p[1]

def p_additive(p):
    '''additive : additive PLUS mult
                | additive MINUS mult'''
    if p[2] == '+':
        p[0] = BinaryExpression(p[1], p[3], ARITHMETIC_OPERATION.PLUS)
    elif p[2] == '-':
        p[0] = BinaryExpression(p[1], p[3], ARITHMETIC_OPERATION.MINUS)

def p_additive_mult(p):
    '''additive : mult'''
    p[0] = p[1]

def p_mult(p):
    '''mult : mult TIMES factor
            | mult DIVIDE factor'''    
    if p[2] == '*':
        p[0] = BinaryExpression(p[1], p[3], ARITHMETIC_OPERATION.TIMES)
    elif p[2] == '/':
        p[0] = BinaryExpression(p[1], p[3], ARITHMETIC_OPERATION.DIVIDE)

def p_mult_factor(p):
    '''mult : factor'''  
    p[0] = p[1]

#def p_mult_unitary(p):
#    '''mult : unitary'''
#    p[0] = p[1]

#def p_unitary(p):
#    '''unitary : factor PLUSPLUS
#               | factor MINUSMINUS'''
#    if p[2] == '++':
#        p[0] = IncrDecrExpression(p[1], INCR_DECR_OPERATION.INCREMENT)
#    elif p[2] == '--':
#        p[0] = IncrDecrExpression(p[1], INCR_DECR_OPERATION.DECREMENT)
    
#def p_negatunit(p):
#    '''negatunit : Factor PLUSPLUS
#                 | factor ''' 
#    if p[2] == '-':
#        p[0] = p[2] != p[3]
#    elif p[2] == '/':
#        p[0] = p[1] / p[3]  

def p_factor_id(p):
    'factor : IDENT' 
    p[0] = IDExpression(p[1])

def p_factor_intnum(p):
    'factor : INTNUMBER' 
    p[0] = NumberExpression(p[1])

def p_factor_floatnum(p):
    'factor : FLOATNUMBER' 
    p[0] = NumberExpression(p[1])

def p_factor_doublenum(p):
    'factor : DOUBLENUMBER' 
    p[0] = DoubleNumberExpression(p[1])

def p_factor_bool(p):
    'factor : BOOLVALUE'
    p[0] = BooleanExpression(p[1])

def p_factor_string(p):
    'factor : STRINGCHAIN'
    p[0] = StringExpression(p[1])

def p_factor_char(p):
    'factor : CHAR'
    p[0] = CharExpression(p[1])

def p_factor_intnegativenum(p):
    'factor : INTNEGATIVENUMBER' 
    p[0] = NegativeNumberExpression(p[1])

def p_factor_floatnegativenum(p):
    'factor : FLOATNEGATIVENUMBER' 
    p[0] = NegativeNumberExpression(p[1])

def p_factor_doublenegativenum(p):
    'factor : DOUBLENEGATIVENUMBER'
    p[0] = NegativeDoubleNumberExpression(p[1])

def p_factor_expr(p):
    'factor : LPAREN expression RPAREN' 
    p[0] = p[2]
                                                                      
# Error rule for syntax errors
def p_error(p):
    print("Syntax error in input!")

# Build the parser
parser = yacc.yacc()