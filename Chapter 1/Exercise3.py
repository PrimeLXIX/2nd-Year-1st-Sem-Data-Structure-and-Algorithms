def text_editor(actions):
    undo_stack = []
    redo_stack = []
    text = ""

    for act in actions:
        if act.startswith("type"):
            char = act.split()[1]
            text += char
            undo_stack.append(("type", char))
            redo_stack.clear()
        elif act == "undo":
            if undo_stack:
                last = undo_stack.pop()
                if last[0] == "type":
                    text = text[:-1]
                    redo_stack.append(last)
        elif act == "redo":
            if redo_stack:
                last = redo_stack.pop()
                if last[0] == "type":
                    text += last[1]
                    undo_stack.append(last)
    return text

# Try:
print(text_editor(["type A", "type B", "undo", "type C", "redo"]))  # ACB
