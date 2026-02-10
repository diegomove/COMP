import sys
from antlr4 import InputStream, CommonTokenStream
from forthLexer import forthLexer
from forthParser import forthParser
from forthVisitor import forthVisitor


class ForthError(Exception):
    pass


class ForthInterpreter(forthVisitor):
    def __init__(self):
        self.stack = []
        self.user_functions = {}
        self.current_func_name = None  # recurse

    def push(self, value):
        self.stack.append(int(value))

    def pop(self):
        if not self.stack:
            raise ForthError("Error: pila buida!")
        return self.stack.pop()

    # Verificació de tamany de pila per cada funció
    def check_stack(self, n):
        if len(self.stack) < n:
            raise ForthError("Error: pila buida!")

    def visitRoot(self, ctx):
        for child in ctx.getChildren():
            self.visit(child)

    def visitDefinition(self, ctx):
        name = ctx.ID().getText().lower()
        self.user_functions[name] = ctx.statement()
        return None

    def visitIfStmt(self, ctx):
        condition = self.pop()

        # IF 0 TRUE ELSE FALSE
        if condition != 0:
            if ctx.thenBlock:
                for stmt in ctx.thenBlock:
                    self.visit(stmt)
        else:
            if ctx.elseBlock:
                for stmt in ctx.elseBlock:
                    self.visit(stmt)
        return None

    def visitNumber(self, ctx):
        val = int(ctx.getText())
        self.push(val)
        return None

    def visitWord(self, ctx):
        word = ctx.ID().getText().lower()

        # ARITMETICA
        if word == '+':
            b = self.pop()
            a = self.pop()
            self.push(a + b)
        elif word == '-':
            b = self.pop()
            a = self.pop()
            self.push(a - b)
        elif word == '*':
            b = self.pop()
            a = self.pop()
            self.push(a * b)
        elif word == '/':
            b = self.pop()
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            a = self.pop()
            self.push(int(a / b))
        elif word == 'mod':
            b = self.pop()
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            a = self.pop()
            self.push(a % b)

        # RELACIONALS
        elif word == '=':
            b = self.pop()
            a = self.pop()
            self.push(-1 if a == b else 0)
        elif word == '<>':
            b = self.pop()
            a = self.pop()
            self.push(-1 if a != b else 0)
        elif word == '<':
            b = self.pop()
            a = self.pop()
            self.push(-1 if a < b else 0)
        elif word == '>':
            b = self.pop()
            a = self.pop()
            self.push(-1 if a > b else 0)

        # BOOLS
        elif word == 'and':
            b = self.pop()
            a = self.pop()
            self.push(a & b)
        elif word == 'or':
            b = self.pop()
            a = self.pop()
            self.push(a | b)
        elif word == 'not':
            a = self.pop()
            self.push(-1 if a == 0 else 0)

        # STACK
        elif word == '.':
            print(self.pop())

        elif word == '.s':
            print(str(self.stack))

        elif word == 'dup':
            self.check_stack(1)
            self.push(self.stack[-1])

        elif word == '2dup':
            self.check_stack(2)
            val1 = self.stack[-2]
            val2 = self.stack[-1]
            self.push(val1)
            self.push(val2)

        elif word == 'drop':
            self.pop()

        elif word == '2drop':
            self.pop()
            self.pop()

        elif word == 'swap':
            b = self.pop()
            a = self.pop()
            self.push(b)
            self.push(a)

        elif word == '2swap':
            d = self.pop()
            c = self.pop()
            b = self.pop()
            a = self.pop()
            self.push(c)
            self.push(d)
            self.push(a)
            self.push(b)

        elif word == 'over':
            self.check_stack(2)
            self.push(self.stack[-2])

        elif word == '2over':
            self.check_stack(4)
            val1 = self.stack[-4]
            val2 = self.stack[-3]
            self.push(val1)
            self.push(val2)

        elif word == 'rot':
            c = self.pop()
            b = self.pop()
            a = self.pop()
            self.push(b)
            self.push(c)
            self.push(a)

        # RECURSE
        elif word == 'recurse':
            if self.current_func_name:
                stmts = self.user_functions[self.current_func_name]
                for stmt in stmts:
                    self.visit(stmt)
            else:
                raise ForthError("Error: recurse fuera de funcion")

        elif word in self.user_functions:
            previous_func = self.current_func_name
            self.current_func_name = word

            statements = self.user_functions[word]
            for stmt in statements:
                self.visit(stmt)

            self.current_func_name = previous_func

        else:
            raise ForthError(f"Error: Unknown word '{word}'")

        return None


def interpret(input_string):
    if not input_string.strip():
        return

    input_stream = InputStream(input_string)
    lexer = forthLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = forthParser(token_stream)
    tree = parser.root()

    if parser.getNumberOfSyntaxErrors() > 0:
        return

    visitor = ForthInterpreter()

    try:
        visitor.visit(tree)
    except ForthError as e:
        print(e)
    except ZeroDivisionError:
        print("Division by zero")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    # GESTIÓ ARGS
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        try:
            with open(filename, 'r') as f:
                content = f.read()
                interpret(content)
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")

    # REPL
    else:
        while True:
            try:
                text = input('>>> ')
                if text.strip() == 'quit()':
                    break
                interpret(text)
            except (EOFError, KeyboardInterrupt):
                break
