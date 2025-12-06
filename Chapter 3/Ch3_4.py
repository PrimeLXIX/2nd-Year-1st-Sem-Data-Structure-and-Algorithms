class TextEditor:
    def __init__(self):
        self.words = []
        self.cursor_pos = 0  

    def process_commands(self, input_str):
        commands = input_str.split(',')
        for cmd in commands:
            cmd = cmd.strip()
            if cmd.startswith('I '):
                self.insert(cmd[2:])
            elif cmd == 'L':
                self.move_left()
            elif cmd == 'R':
                self.move_right()
            elif cmd == 'B':
                self.backspace()
            elif cmd == 'D':
                self.delete()

    def insert(self, word):
        self.words.insert(self.cursor_pos, word)
        self.cursor_pos += 1

    def move_left(self):
        if self.cursor_pos > 0:
            self.cursor_pos -= 1

    def move_right(self):
        if self.cursor_pos < len(self.words):
            self.cursor_pos += 1

    def backspace(self):
        if self.cursor_pos > 0:
            self.words.pop(self.cursor_pos - 1)
            self.cursor_pos -= 1

    def delete(self):
        if self.cursor_pos < len(self.words):
            self.words.pop(self.cursor_pos)

    def get_display(self):
        display = self.words.copy()
        display.insert(self.cursor_pos, '|')
        return ' '.join(display)

editor = TextEditor()
input_str = input("Enter Input : ").strip()
editor.process_commands(input_str)
print(editor.get_display())