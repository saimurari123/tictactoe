"""
Tic Tac Toe Player
"""

import math
import copy
X = "X"
O = "O"
EMPTY = None
computer='X'

def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]

def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Count how many Xs and Os are on the board
    x_count = sum(row.count("X") for row in board)
    o_count = sum(row.count("O") for row in board)

    # X always goes first
    if x_count <= o_count:
        return "X"
    else:
        return "O"

            

                
    


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    action=set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                action.add((i,j))
    
    return action      

def result(board, action):
    """
    Returns a new board that results from making move (i, j) on the board.
    # """
    if action not in actions(board):
        raise Exception('Invalid')
    row,col=action
    board_cpy=copy.deepcopy(board)
    board_cpy[row][col]=player(board)
    return board_cpy

def check_row(board,player):
    for row in range(3):
        if board[row][0]==player and board[row][1]==player and board[row][2]==player:
            return True
    return False
def check_col(board,player):
    for col in range(3):
        if board[0][col]==player and board[1][col]==player and board[2][col]==player:
            return True
    return False
def diag1(board,player):
    count=0
    for row in range(3):
        for col in range(3):
            if row==col and board[row][col]==player:
                count+=1
    if count==3:
        return True
    return False
def diag2(board,player):
    count=0
    for row in range(3):
        for col in range(3):
            if (row+col)==2 and board[row][col]==player:
                count+=1
    if count==3:
        return True
    return False
def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    if check_col(board,X) or check_row(board,X) or diag1(board,X) or diag2(board,X):
        return X
    elif  check_col(board,O) or check_row(board,O) or diag1(board,O) or diag2(board,O):
        return O
    else:
        return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board)==X: 
        return True
    if winner(board)==O:
        return True
    if board_full(board):
        return True
    return False
        
def board_full(board):
    for row in range(0,3):
        for col in range(0,3):
            if board[row][col]==EMPTY:
                return False
    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board)=='X':
        return 1
    elif winner(board)=='O':
        return -1
    else:
        return 0


def minimax(board):
    if terminal(board):
        return None

    turn = player(board)

    if turn == X:
        best_val = -math.inf
        best_move = None
        for action in actions(board):
            move_val = min_value(result(board, action))
            if move_val > best_val:
                best_val = move_val
                best_move = action
        return best_move

    else:
        best_val = math.inf
        best_move = None
        for action in actions(board):
            move_val = max_value(result(board, action))
            if move_val < best_val:
                best_val = move_val
                best_move = action
        return best_move


def max_value(board):
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v
    



def empty_board(board):
    empty=True
    for row in range(0,3):
        for col in range(0,3):
            if board[row][col]!=EMPTY:
                empty=False
    return empty

