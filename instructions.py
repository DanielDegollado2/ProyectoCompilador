from enum import Enum

class INCR_DECR_OPERATION(Enum) :
    INCREMENT = 1
    DECREMENT = 2

class Instruction:
    '''Classes for different instructions'''

class Write(Instruction) :
    def __init__(self,  ch) :
        self.ch = ch

class While(Instruction) :
    def __init__(self, expLogic, instructions = []) :
        self.expLogic = expLogic
        self.instructions = instructions

class DeclarationOne(Instruction) :
    def __init__(self, id = "", type = "") :
        self.id = id
        self.type = type

class DeclarationMult(Instruction) :
    def __init__(self, id, type) :
        self.id = id
        self.type = type

class Assignation(Instruction) :
    def __init__(self, id, value = []) :
        self.id = id
        self.value = value

class IfElse(Instruction) :
    def __init__(self, exp, instrTrue, instrFalse) :
        self.exp = exp
        self.instrTrue = instrTrue
        self.instrFalse = instrFalse

class If(Instruction) :
    def __init__(self, exp, instr) :
        self.exp = exp
        self.instr = instr

class For(Instruction) :
    def __init__(self, assign, expLogic, incrdecr, instructions) :
        self.assign = assign
        self.expLogic = expLogic
        self.incrdecr = incrdecr
        self.instructions = instructions

class IncrDecrInstruction(Instruction) :
    def __init__(self, id, operator):
        self.id = id
        self.operator = operator


