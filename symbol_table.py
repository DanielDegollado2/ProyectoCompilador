from enum import Enum

class Symbol() :
    def __init__(self, id, type, value) :
        self.id = id
        self.type = type
        self.value = value

class SymbolTable() :
    def __init__(self, symbols = {}) :
        self.symbols = symbols

    def add(self, symbol) :
        self.symbols[symbol.id] = symbol
    
    def get(self, id) :
        if not id in self.symbols :
            print('error: variable ', id, ' not defined.')
            exit()
        else:
            return self.symbols[id]
        
    def check_declaration(self, id) :
        if not id in self.symbols :
            return None
        else:
            return self.symbols[id]

    def update(self, symbol) :
        if not symbol.id in self.symbols :
            print('error: variable ', symbol.id, ' not defined.')
            exit()
    
        else :
            self.symbols[symbol.id] = symbol