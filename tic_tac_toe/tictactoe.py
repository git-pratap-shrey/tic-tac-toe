import copy

X = "X"
O = "O"
EMPTY = None
SIZE = 3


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
    x_moves = 0
    o_moves = 0
    
    for row in board:
        for cell in row:
            if cell != EMPTY:
                if cell == X:
                    x_moves += 1
                else:
                    o_moves += 1
                    
    
    if o_moves >= x_moves:
        return X
    
    return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions_set = set()
    
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == EMPTY:
                actions_set.add((i,j)) 
                
    return actions_set


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    this_board = copy.deepcopy(board)
    turn = player(this_board)
    
    this_board[action[0]][action[1]] = turn
    
    return this_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    
    # horizontal
    for row in board:
        temp = row[0]
        flag = True
        for cell in row:
            if temp == cell:
                continue
            flag = False
            break
        if flag:
            return temp
        
    # vertical
    for i in range(SIZE):
        temp = board[0][i]
        flag = True
        for j in range(SIZE):
            if board[j][i] == temp:
                continue
            flag = False
            break
        if flag:
            return temp
    
    # both diagonals
    temp = board[int(SIZE/2)][int(SIZE/2)]
    flag_0 = True
    flag_1 = True
    for i in range(SIZE):
        if board[i][i] == temp:
            continue
        flag_0 = False
        break
    
    for i in range(SIZE):
        if board[SIZE-(i+1)][i] == temp:
            continue
        flag_1 = False
        break
            
    
    
    if flag_0 or flag_1:
        return temp
    
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # tie
    flag = True
    for row in board:
        for cell in row:
            if cell == EMPTY:
                flag = False
                break
    
    if flag:
        return flag
    
    # if there is a winner, the game has ended
    WINNER = winner(board)
    if WINNER != None:        
        return True
    
    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    # all cases
    value = 0
    
    # if X won
    WINNER = winner(board)
    if WINNER == X:
        value = 1
        
    # if O won
    elif WINNER == O:
        value = -1
    
    return value


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    def MAX(board):
        
        this_board = copy.deepcopy(board)
        values = []
        ACTIONS = actions(board)
        
        # get all possible actions and choose one
        for ACTION in ACTIONS:     
            this_board = copy.deepcopy(board)                                         
            this_board = result(board,ACTION)    # get the resulting board from the action                                                
            if terminal(this_board):             # find and add it's utility to a list if the board is terminal
                values.append((ACTION, utility(this_board)))
                
            else:                                # if utility can't be determined, find the state resulting from the MIN player's turn after this action
                actionANDvalue_tuple = MIN(this_board)
                values.append((ACTION, actionANDvalue_tuple[1]))
                                                 
            
            
        # get the action that provides maximum utility
        max_value = -1
        max_action = None
        for _ in values:
            if _[1] >= max_value:
                max_action = _[0]
                max_value = _[1]
        
        # return the max_action
        return (max_action,max_value)
    
   
    def MIN(board):
        this_board = copy.deepcopy(board)
        values = []
        ACTIONS = actions(board)
        
        # get all possible actions and choose one
        for ACTION in ACTIONS: 
            this_board = copy.deepcopy(board)
            
            # print(f"action{ACTION}")  
            # print("")                    
                                   
            this_board = result(board,ACTION)    # get the resulting board from the action 
            
            # print(f"this_board{this_board}")               
            # print("")
                                            
            if terminal(this_board):             # find and add it's utility to a list if the board is terminal
                
                # print(f"directly added - {(ACTION, utility(this_board))}")
                # print("")
                
                values.append((ACTION, utility(this_board)))
                
            else:                                # if utility can't be determined, find the state resulting from the MAX player's turn after this action
                actionANDvalue_tuple = MAX(this_board)
                
                # print(f"indirectly adding - {actionANDvalue_tuple}")
                # print("")
                
                values.append((ACTION, actionANDvalue_tuple[1]))
                                                 
            
            
        # get the action that provides minimum utility
        min_value = 1
        min_action = None
        for _ in values:
            if _[1] <= min_value:
                min_action = _[0]
                min_value = _[1]
        
        # return the min_action
        return (min_action, min_value)
    
       
    PLAYER = player(board)
    
    if PLAYER == X:
        return MAX(board)[0]
    elif PLAYER == O:
        return MIN(board)[0]
    
