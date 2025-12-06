class Instruction:
    def execute(self, stack):
        return None 

class Add(Instruction):
    def execute(self, stack):
        if len(stack) < 2:
            return "Invalid instruction: +"
        b = stack.pop()
        a = stack.pop()
        stack.append(a + b)

class Sub(Instruction):
    def execute(self, stack):
        if len(stack) < 2:
            return "Invalid instruction: -"
        b = stack.pop()  
        a = stack.pop()  
        stack.append(b - a)  

class Mul(Instruction):
    def execute(self, stack):
        if len(stack) < 2:
            return "Invalid instruction: *"
        b = stack.pop()
        a = stack.pop()
        stack.append(a * b)

class Div(Instruction):
    def execute(self, stack):
        if len(stack) < 2:
            return "Invalid instruction: /"
        b = stack.pop()   
        a = stack.pop()  
        if b == 0:
            return "Division by zero"
        stack.append(b // a)  

class Dup(Instruction):
    def execute(self, stack):
        if not stack:
            return "Invalid instruction: DUP"
        stack.append(stack[-1])

class PopInstr(Instruction):
    def execute(self, stack):
        if not stack:
            return "Invalid instruction: POP"
        stack.pop()

class Push(Instruction):
    def __init__(self, value):
        self.value = value
    
    def execute(self, stack):
        stack.append(self.value)

class Invalid(Instruction):
    def __init__(self, token):
        self.token = token
    
    def execute(self, stack):
        return f"Invalid instruction: {self.token}"

class Calculator:
    def __init__(self):
        self.stack = []
    
    def parse_instruction(self, token):
        if token == '+':
            return Add()
        elif token == '-':
            return Sub()
        elif token == '*':
            return Mul()
        elif token == '/':
            return Div()
        elif token == 'DUP':
            return Dup()
        elif token == 'POP':
            return PopInstr()
        elif token.lstrip('-').isdigit():
            return Push(int(token))
        else:
            return Invalid(token)
    
    def run(self, instructions):
        self.stack = []
        tokens = instructions.split()
        
        for token in tokens:
            instr = self.parse_instruction(token)
            error = instr.execute(self.stack)
            if error:
                return error
        
        return self.stack[-1] if self.stack else 0

if __name__ == "__main__":
    calc = Calculator()
    print("* Stack Calculator *")
    instructions = input("Enter arguments : ")
    calc = Calculator()
    result = calc.run(instructions)
    print(result)

