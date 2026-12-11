tools = []
print("Starting list:", tools)

tools.append("editor")
tools.append("terminal")
tools.append("browser")
tools.append("Git")
print("After appending four items:", tools)

tools.insert(1, "Python")
print("After inserting at position 1:", tools)

removed_item = tools.pop()
print("Popped item:", removed_item)
print("After pop:", tools)
