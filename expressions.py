from enum import Enum

class ARITHMETIC_OPERATION(Enum) :
    PLUS = 1
    MINUS = 2
    TIMES = 3
    DIVIDE = 4

class RELATIONAL_EXPRESSION_OPERATION(Enum) :
    GREATER = 1
    LESS = 2
    EQUALTO = 3
    DIFFERENT = 4
    EQGREATER = 5
    EQLESS = 6

class LOGICAL_EXPRESSION_OPERATION(Enum) :
    OR = 1
    AND = 2

class Expression:
    '''
       Classes for different expressions
    '''

class BinaryExpression(Expression) :
    def __init__(self, exp1, exp2, operator) :
        self.exp1 = exp1
        self.exp2 = exp2
        self.operator = operator

class NumberExpression(Expression) :
    def __init__(self, val = 0) :
        self.val = val

class NegativeNumberExpression(Expression) :
    def __init__(self, val = 0) :
        self.val = val

class DoubleNumberExpression(Expression) :
    def __init__(self, val):
        self.val = val

class NegativeDoubleNumberExpression(Expression):
    def __init__(self, val):
        self.val = val

class IDExpression(Expression) :
    def __init__(self, id = "") :
        self.id = id

class BooleanExpression(Expression) :
    def __init__(self, val) :
        self.val = val

class StringExpression(Expression) :
    def __init__(self, chain = ""):
        self.chain = chain

class CharExpression(Expression) :
    def __init__(self, char = ""):
        self.char = char

class RelationalExpression(Expression) :
    def __init__(self, exp1, exp2, operator) :
        self.exp1 = exp1
        self.exp2 = exp2
        self.operator = operator

class LogicalExpression(Expression) :
    def __init__(self, exp1, exp2, operator) :
        self.exp1 = exp1
        self.exp2 = exp2
        self.operator = operator