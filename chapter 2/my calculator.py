buttons = [
    ('(', 1, 0), (')', 1, 1), ('%', 1, 2), ('/', 1, 3),
    ...
]
('Button ka text', row_no, column_no)
('%', 1, 2)
elif text == '√':
    btn = tk.Button(..., command=lambda: press("**0.5"))
buttons = [
    ...
    ('√', 6, 0)  # 🔵 New line add kiya for square root
]
for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(..., command=equal)
    elif text == 'C':
        btn = tk.Button(..., command=clear)
    else:
        btn = tk.Button(..., command=lambda t=text: press(t))  # yahi press() sab kuch set karta hai
