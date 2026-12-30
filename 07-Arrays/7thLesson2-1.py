tic_tac_toe_board = [
   ['X', 'O', 'X'],
   [' ', 'X', 'O'],
   ['O', ' ', 'X']
]

# for row in tic_tac_toe_board:
#     print(row)#end=" " means that the cursor is not moved to the next line; a space is printed instead
# tic_tac_toe_board = [
#     ['X', 'O', 'X'],
#     [' ', 'X', 'O'],
#     ['O', ' ', 'X']
# ]

for row in tic_tac_toe_board:
    for cell in row:
        print(cell, end=" ")
    print()