import yacc as y
import symbol_table as TS
import re
from instructions import *
from expressions import *

def solve_expression(exp, ts) :
    if isinstance(exp, BinaryExpression) :
        exp1 = solve_expression(exp.exp1, ts)
        exp2 = solve_expression(exp.exp2, ts)
        if type(exp1) is str or type(exp2) is str:
            if exp.operator ==ARITHMETIC_OPERATION.PLUS : 
                if type(exp1) is str and type(exp2) is str : return exp1 + exp2 
                else: 
                    print("error: Operator '+' cannot be applied to operands of type 'string' and an operand of another type")
                    exit()
            if exp.operator == ARITHMETIC_OPERATION.MINUS : 
                print("error: Operator '-' cannot be applied to operands of type 'string'")
                exit()
            if exp.operator == ARITHMETIC_OPERATION.TIMES : 
                print("error: Operator '*' cannot be applied to operands of type 'string'")
                exit()
            if exp.operator == ARITHMETIC_OPERATION.DIVIDE : 
                print("error: Operator '/' cannot be applied to operands of type 'string'")
                exit()
        elif isinstance(exp.exp1, DoubleNumberExpression) or isinstance(exp.exp2, DoubleNumberExpression) or isinstance(exp.exp1, NegativeDoubleNumberExpression) or isinstance(exp.exp2, NegativeDoubleNumberExpression):
             
             doublevalue = 0
             if exp.operator == ARITHMETIC_OPERATION.PLUS :
                 doublevalue = exp1 + exp2
                 return DoubleNumberExpression(doublevalue)
             if exp.operator == ARITHMETIC_OPERATION.MINUS :
                 doublevalue = exp1 - exp2
                 return DoubleNumberExpression(doublevalue)
             if exp.operator == ARITHMETIC_OPERATION.TIMES :
                 doublevalue = exp1 * exp2
                 return DoubleNumberExpression(doublevalue)
             if exp.operator == ARITHMETIC_OPERATION.DIVIDE :
                 doublevalue = exp1 / exp2
                 return DoubleNumberExpression(doublevalue)
        else :
            if exp.operator == ARITHMETIC_OPERATION.PLUS : return exp1 + exp2
            if exp.operator == ARITHMETIC_OPERATION.MINUS : return exp1 - exp2
            if exp.operator == ARITHMETIC_OPERATION.TIMES : return exp1 * exp2
            if exp.operator == ARITHMETIC_OPERATION.DIVIDE : return exp1 / exp2

    elif isinstance(exp, NumberExpression) :
        return exp.val
    elif isinstance(exp, IDExpression) :
        return ts.get(exp.id).value
    elif isinstance(exp, BooleanExpression):
        return exp.val
    elif isinstance(exp, StringExpression):
        return exp.chain
    elif isinstance(exp, CharExpression):
        return exp.char
    elif isinstance(exp, NegativeNumberExpression):
        return exp.val * -1
    elif isinstance(exp, DoubleNumberExpression):
        return float(exp.val)
    elif isinstance(exp, NegativeDoubleNumberExpression):
        return float(exp.val) * -1

def solve_relational_expression(expRel, ts):
     if isinstance(expRel, RelationalExpression) :
        exp1 = solve_expression(expRel.exp1, ts)
        exp2 = solve_expression(expRel.exp2, ts)
        if type(exp1) is str or type(exp2) is str:
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQUALTO: 
                if type(exp1) is str and type(exp2) is str : return exp1 == exp2 
                else: 
                    print("error: Operator '==' cannot be applied to operands of type 'string' and an operand of another type")
                    exit()
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.GREATER : 
                print("error: Operator '>' cannot be applied to operands of type 'string'")
                exit()
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.LESS : 
                print("error: Operator '<' cannot be applied to operands of type 'string'")
                exit()
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQGREATER: 
                print("error: Operator '>=' cannot be applied to operands of type 'string'")
                exit()
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQLESS: 
                print("error: Operator '<=' cannot be applied to operands of type 'string'")
                exit()
        else :
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQUALTO: return exp1 == exp2 
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.GREATER : return exp1 > exp2 
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.LESS : return exp1 < exp2 
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQGREATER : return exp1 >= exp2 
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.EQLESS : return exp1 <= exp2 
            if expRel.operator == RELATIONAL_EXPRESSION_OPERATION.DIFFERENT : return exp1 != exp2

def solve_logical_expression(expLog, ts):
    if isinstance(expLog, LogicalExpression):
        if not isinstance(expLog.exp1, RelationalExpression) or not isinstance(expLog.exp2, RelationalExpression):
            if isinstance(expLog.exp1, RelationalExpression):
                exp1 = solve_relational_expression(expLog.exp1, ts)
            elif isinstance(expLog.exp2, RelationalExpression):
                exp2 = solve_relational_expression(expLog.exp2, ts)
            elif not isinstance(expLog.exp1, RelationalExpression):
                print("Noinstance")
                exp1 = solve_expression(expLog.exp1, ts)
            elif not isinstance(expLog.exp2, RelationalExpression):
                print("Noinstance2")
                exp2 = solve_expression(expLog.exp2, ts)

            if expLog.operator == LOGICAL_EXPRESSION_OPERATION.AND : 
                print(f"error : Operator '&&' cannot be applied to operands of type 'int' and '{type(exp2)}'")
                exit()
            if expLog.operator == LOGICAL_EXPRESSION_OPERATION.OR : 
                print(f"error : Operator '||' cannot be applied to operands of type 'int' and '{type(exp2)}'")
                exit()
        else:
            exp1 = solve_relational_expression(expLog.exp1, ts)
            exp2 = solve_relational_expression(expLog.exp2, ts)

            if expLog.operator == LOGICAL_EXPRESSION_OPERATION.AND : return exp1 and exp2
            if expLog.operator == LOGICAL_EXPRESSION_OPERATION.OR : return exp1 or exp2
        
def solve_variable_type(var):
    if type(var) is int:
        return TS.TIPO_DATO.INT
    elif type(var) is float:
        return TS.TIPO_DATO.FLOAT

def process_declaration_one(instr, ts):
    if ts.check_declaration(instr.id[0]) == None:
        symbol = TS.Symbol(instr.id[0], instr.type , 0)      
        ts.add(symbol)
    else :
        print(f"error : A local variable or function named '{instr.id[0]}' is already defined in this scope")
        exit()
        

def process_declaration_mult(instr, ts):
    for id in instr.id:
        if ts.check_declaration(id) == None:
            symbol = TS.Symbol(id, instr.type , 0)      
            ts.add(symbol)
        else:
            print(f"error : A local variable or function named '{id}' is already defined in this scope")
            exit()

def process_assignation(instr, ts):
    type_id = ts.get(instr.id).type
    val = solve_expression(instr.value, ts) 
    type_valList = re.findall(r"'([^']*)'", str(type(val)))
    type_val = type_valList[0]
    if type_id == "double":
        if isinstance(instr.value, DoubleNumberExpression):
            symbol = TS.Symbol(instr.id, type_id, val)
            ts.update(symbol)
        elif isinstance(instr.value, NegativeDoubleNumberExpression):
            symbol = TS.Symbol(instr.id, type_id, val)
            ts.update(symbol)
        elif isinstance(val, DoubleNumberExpression):
            symbol = TS.Symbol(instr.id, type_id, val.val)
            ts.update(symbol)
        elif isinstance(instr.value, CharExpression):
            print(f"error : Cannot implicitly convert type 'char' to 'double'.")
            exit()
        else:
            print(f"error : Cannot implicitly convert type '{type_val}' to '{type_id}'.")
            exit()
    elif type_id == "char":
        if isinstance(instr.value, CharExpression):
            symbol = TS.Symbol(instr.id, type_id, val)
            ts.update(symbol)
        elif isinstance(instr.value, DoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to 'char'.")
            exit()
        else:
            print(f"error : Cannot implicitly convert type '{type_val}' to '{type_id}'.")
            exit()
    else:
        if type_id == "float" and isinstance(instr.value, DoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "int" and isinstance(instr.value, DoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "bool" and isinstance(instr.value, DoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "string" and isinstance(instr.value, DoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "float" and isinstance(instr.value, CharExpression):
            print(f"error : Cannot implicitly convert type 'char' to '{type_id}'.")
            exit()
        elif type_id == "int" and isinstance(instr.value, CharExpression):
            print(f"error : Cannot implicitly convert type 'char' to '{type_id}'.")
            exit()
        elif type_id == "bool" and isinstance(instr.value, CharExpression):
            print(f"error : Cannot implicitly convert type 'char' to '{type_id}'.")
            exit()
        elif type_id == "string" and isinstance(instr.value, CharExpression):
            print(f"error : Cannot implicitly convert type 'char' to '{type_id}'.")
            exit()
        if type_id == "float" and isinstance(instr.value, NegativeDoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "int" and isinstance(instr.value, NegativeDoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "bool" and isinstance(instr.value, NegativeDoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
        elif type_id == "string" and isinstance(instr.value, NegativeDoubleNumberExpression):
            print(f"error : Cannot implicitly convert type 'double' to '{type_id}'.")
            exit()
            
        val = solve_expression(instr.value, ts)
        type_valList = re.findall(r"'([^']*)'", str(type(val)))
        type_val = type_valList[0]
        if type_val == "str":
            type_val = "string"
        if type_id == type_val:
            symbol = TS.Symbol(instr.id, type_id, val)
            ts.update(symbol)
        else:
            print(f"error : Cannot implicitly convert type '{type_val}' to '{type_id}'.")
            exit()

def process_write(instr, ts):
    chain = solve_expression(instr.ch, ts)
    if chain != None: print(chain)
    else:
        chain = solve_relational_expression(instr.ch, ts)
        if chain != None: print(chain)

def process_if_else(instr, ts):
    conditional = solve_relational_expression(instr.exp, ts)
    if conditional != None:
        if conditional : process_instructions(instr.instrTrue, ts)
        else: process_instructions(instr.instrFalse, ts)
    else:
        conditional = solve_logical_expression(instr.exp, ts)
        if conditional != None:
            if conditional : process_instructions(instr.instrTrue, ts)
            else: process_instructions(instr.instrFalse, ts)
        else:
            conditional = solve_expression(instr.expLogic, ts)
            if type(conditional) is not bool:
                print(f"error : not a boolean expression")
                exit()
            else:
                if conditional : 
                    process_instructions(instr.instructions, ts)
                    process_while(instr, ts)

def process_if(instr, ts):
    conditional = solve_relational_expression(instr.exp, ts)
    if conditional != None:
        if conditional : process_instructions(instr.instr, ts)
    else:
        conditional = solve_logical_expression(instr.exp, ts)
        if conditional != None:
            if conditional : process_instructions(instr.instr, ts)
        else:
            conditional = solve_expression(instr.expLogic, ts)
            if type(conditional) is not bool:
                print(f"error : not a boolean expression")
                exit()
            else:
                if conditional : 
                    process_instructions(instr.instructions, ts)
                    process_while(instr, ts)

def process_while(instr, ts):
    conditional = solve_relational_expression(instr.expLogic, ts)
    if conditional != None:
        if conditional : 
            process_instructions(instr.instructions, ts)
            process_while(instr, ts)
    else:
        conditional = solve_logical_expression(instr.expLogic, ts)
        if conditional != None:
            if conditional : 
                process_instructions(instr.instructions, ts)
                process_while(instr, ts)
        else:
            conditional = solve_expression(instr.expLogic, ts)
            if type(conditional) is not bool:
                print(f"error : not a boolean expression")
                exit()
            else:
                if conditional : 
                    process_instructions(instr.instructions, ts)
                    process_while(instr, ts)
                
def process_incr_decr(instr, ts):
    if not isinstance(instr.id, IDExpression):
            print("error: The operand of an increment or decrement operator must be a variable, property or indexer")
            exit()
    else :
        exp1 = ts.get(instr.id.id).value
        if instr.operator == INCR_DECR_OPERATION.INCREMENT : 
            symbol = TS.Symbol(instr.id.id, ts.get(instr.id.id).type, exp1 + 1)
            ts.update(symbol)
        if instr.operator == INCR_DECR_OPERATION.DECREMENT : 
            symbol = TS.Symbol(instr.id.id, ts.get(instr.id.id).type, exp1 - 1)
            ts.update(symbol)

def process_for(instr, ts):
    if not isinstance(instr.assign, Instruction):
        print("error : Only assignment, call, increment, decrement, await, and new object expressions can be used as a statement")
        exit()
    elif not isinstance(instr.incrdecr, Instruction):
        print("error : Only assignment, call, increment, decrement, await, and new object expressions can be used as a statement")  
        exit()
    else:
        process_instructions([instr.assign], ts)
        if isinstance(instr.expLogic, RelationalExpression):
            conditional = solve_relational_expression(instr.expLogic, ts)
        elif isinstance(instr.expLogic, BooleanExpression):
            conditional = solve_expression(instr.expLogic, ts)
        elif isinstance(instr.expLogic, IDExpression):
            conditional = solve_expression(instr.expLogic, ts)
        elif isinstance(instr.expLogic, LogicalExpression):
            conditional = solve_logical_expression(instr.expLogic, ts)
 
        if type(conditional) is not bool:
            print(f"error : not a boolean expression")
            exit()
        else:
            process_for_instructions(instr, ts)
                
def process_for_instructions(instr, ts):
    if isinstance(instr.expLogic, RelationalExpression):
        conditional = solve_relational_expression(instr.expLogic, ts)
    elif isinstance(instr.expLogic, BooleanExpression):
        conditional = solve_expression(instr.expLogic, ts)
    elif isinstance(instr.expLogic, IDExpression):
            conditional = solve_expression(instr.expLogic, ts)
    elif isinstance(instr.expLogic, LogicalExpression):
            conditional = solve_logical_expression(instr.expLogic, ts)

    if conditional :
        process_instructions(instr.instructions, ts)
        process_instructions([instr.incrdecr], ts)
        process_for_instructions(instr, ts)
        
def process_instructions(instructions, ts) :
    for instr in instructions :
        if isinstance(instr, DeclarationOne) : process_declaration_one(instr, ts)
        elif isinstance(instr, DeclarationMult) : process_declaration_mult(instr, ts)
        elif isinstance(instr, Assignation) : process_assignation(instr, ts)
        elif isinstance(instr, Write) : process_write(instr, ts)
        elif isinstance(instr, IfElse) : process_if_else(instr, ts)
        elif isinstance(instr, If) : process_if(instr, ts)
        elif isinstance(instr, While) : process_while(instr, ts)
        elif isinstance(instr, IncrDecrInstruction) : process_incr_decr(instr, ts)
        elif isinstance(instr, For) : process_for(instr, ts)
        else : 
            print('error: Invalid instruction')
            exit()

'============================================================================================================================================'
f = open("./input_program.txt", "r")
input = f.read()

instructions = y.parser.parse(input)
ts_global = TS.SymbolTable()

process_instructions(instructions , ts_global)

