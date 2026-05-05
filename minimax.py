"""
Minimax AI for Connect Four (No Pruning)
Standard minimax algorithm at specified depth
"""

from game import (
    create_board,
    get_valid_locations,
    is_terminal_node,
    check_winning_move,
    score_position,
    get_next_open_row,
    drop_piece,
)
import copy


def minimax(board, depth, maximizing_player):
    """
    Standard minimax algorithm without alpha-beta pruning.
    Tracks nodes expanded during search.
    
    Args:
        board: the current game board
        depth: how many moves ahead to look
        maximizing_player: True if we're maximizing (AI's turn), False if minimizing (opponent's turn)
    
    Returns:
        (best_score, best_column, nodes_expanded) - the score, best move, and node count
    """
    
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    
    # Terminal states: depth 0 or game over
    if depth == 0 or is_terminal:
        # If someone won, return extreme scores
        if is_terminal:
            if check_winning_move(board, 2):  # AI won
                return (100000, None, 1)
            elif check_winning_move(board, 1):  # Player won
                return (-100000, None, 1)
            else:  # Draw
                return (0, None, 1)
        
        # Depth limit reached, evaluate position
        score = score_position(board, 2) - score_position(board, 1)
        return (score, None, 1)
    
    best_column = None
    total_nodes = 1  # Count this node
    
    if maximizing_player:
        # AI is playing (piece 2) - maximize score
        max_eval = float('-inf')
        for col in valid_locations:
            # Try this move
            row = get_next_open_row(board, col)
            board_copy = copy.deepcopy(board)
            drop_piece(board_copy, row, col, 2)
            
            # Recurse
            eval_score, _, nodes_count = minimax(board_copy, depth - 1, False)
            total_nodes += nodes_count
            
            if eval_score > max_eval:
                max_eval = eval_score
                best_column = col
        
        return (max_eval, best_column, total_nodes)
    
    else:
        # Player is playing (piece 1) - minimize score
        min_eval = float('inf')
        for col in valid_locations:
            # Try this move
            row = get_next_open_row(board, col)
            board_copy = copy.deepcopy(board)
            drop_piece(board_copy, row, col, 1)
            
            # Recurse
            eval_score, _, nodes_count = minimax(board_copy, depth - 1, True)
            total_nodes += nodes_count
            
            if eval_score < min_eval:
                min_eval = eval_score
                best_column = col
        
        return (min_eval, best_column, total_nodes)


def minimax_alpha_beta(board, depth, alpha, beta, maximizing_player):
    """
    Minimax algorithm with alpha-beta pruning.
    Tracks nodes expanded during search.
    
    Args:
        board: the current game board
        depth: how many moves ahead to look
        alpha: best score the maximizing player can guarantee (initially -infinity)
        beta: best score the minimizing player can guarantee (initially +infinity)
        maximizing_player: True if we're maximizing (AI's turn), False if minimizing (opponent's turn)
    
    Returns:
        (best_score, best_column, nodes_expanded) - the score, best move, and node count
    """
    
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    
    # Terminal states: depth 0 or game over
    if depth == 0 or is_terminal:
        # If someone won, return extreme scores
        if is_terminal:
            if check_winning_move(board, 2):  # AI won
                return (100000, None, 1)
            elif check_winning_move(board, 1):  # Player won
                return (-100000, None, 1)
            else:  # Draw
                return (0, None, 1)
        
        # Depth limit reached, evaluate position
        score = score_position(board, 2) - score_position(board, 1)
        return (score, None, 1)
    
    best_column = None
    total_nodes = 1  # Count this node
    
    if maximizing_player:
        # AI is playing (piece 2) - maximize score
        max_eval = float('-inf')
        for col in valid_locations:
            # Try this move
            row = get_next_open_row(board, col)
            board_copy = copy.deepcopy(board)
            drop_piece(board_copy, row, col, 2)
            
            # Recurse
            eval_score, _, nodes_count = minimax_alpha_beta(board_copy, depth - 1, alpha, beta, False)
            total_nodes += nodes_count
            
            if eval_score > max_eval:
                max_eval = eval_score
                best_column = col
            
            # Alpha-beta pruning
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break  # Beta cutoff - prune remaining branches
        
        return (max_eval, best_column, total_nodes)
    
    else:
        # Player is playing (piece 1) - minimize score
        min_eval = float('inf')
        for col in valid_locations:
            # Try this move
            row = get_next_open_row(board, col)
            board_copy = copy.deepcopy(board)
            drop_piece(board_copy, row, col, 1)
            
            # Recurse
            eval_score, _, nodes_count = minimax_alpha_beta(board_copy, depth - 1, alpha, beta, True)
            total_nodes += nodes_count
            
            if eval_score < min_eval:
                min_eval = eval_score
                best_column = col
            
            # Alpha-beta pruning
            beta = min(beta, eval_score)
            if beta <= alpha:
                break  # Alpha cutoff - prune remaining branches
        
        return (min_eval, best_column, total_nodes)
