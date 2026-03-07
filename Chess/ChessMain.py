import pygame as p
import ChessEngine, ChessAI
import os


p.init()  # Initialize pygame
p.mixer.init()  # Initialize audio module

board_width = board_height = 680  # Can switch to 512 if screen is too big
dimension = 8  # Dimensions of a chess board are 8x8
sq_size = board_height // dimension
max_fps = 15  # For animations
images = {}
sounds = {}
colours = [p.Color('#EBEBD0'), p.Color('#769455')]  # Board colours

# Move log specifications
move_log_panel_width = 210  # May want to adjust this if the board_width/board_height is changed.
move_log_panel_height = board_height


def load_images():
    """Initialize a global dictionary of images"""
    pieces = ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR', 'bP',
              'wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR', 'wP']
    base_dir = os.path.dirname(os.path.abspath(__file__))
    for piece in pieces:
        img_path = os.path.join(base_dir, f'images/{piece}.png')
        images[piece] = p.transform.smoothscale(p.image.load(img_path), (sq_size, sq_size))


def load_sounds():
    """Load all necessary audio files into a global dictionary"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sounds['capture'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/capture.mp3'))
    sounds['castle'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/castle.mp3'))
    sounds['game-end'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/game-end.mp3'))
    sounds['game-start'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/game-start.mp3'))
    sounds['illegal'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/illegal.mp3'))
    sounds['move-check'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/move-check.mp3'))
    sounds['move-self'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/move-self.mp3'))
    sounds['premove'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/premove.mp3'))
    sounds['promote'] = p.mixer.Sound(os.path.join(base_dir, 'sounds/promote.mp3'))


def main_menu(screen):
    font = p.font.SysFont('Helvetica', 50, True, False)
    small_font = p.font.SysFont('Helvetica', 30, True, False)
    
    ai_mode = 'easy'
    time_limit = 180
    center_x = screen.get_width() // 2
    
    pvp_rect = p.Rect(0, 0, 300, 50)
    pvp_rect.center = (center_x, 200)
    
    pva_w_rect = p.Rect(0, 0, 300, 50)
    pva_w_rect.center = (center_x, 280)
    
    pva_b_rect = p.Rect(0, 0, 300, 50)
    pva_b_rect.center = (center_x, 360)
    
    diff_rect = p.Rect(0, 0, 400, 50)
    diff_rect.center = (center_x, 440)
    
    time_rect = p.Rect(0, 0, 400, 50)
    time_rect.center = (center_x, 520)
    
    running = True
    while running:
        screen.fill(p.Color('#2d2d2e'))
        
        # Title
        title = font.render('Grandmaster Chess', True, p.Color('white'))
        title_rect = title.get_rect()
        title_rect.center = (center_x, 100)
        screen.blit(title, title_rect)
        
        mouse_pos = p.mouse.get_pos()
        
        # Player vs Player Button
        pvp_hover = pvp_rect.collidepoint(mouse_pos)
        p.draw.rect(screen, p.Color('#5c5c5e') if pvp_hover else p.Color('#3c3c3e'), pvp_rect, border_radius=10)
        pvp_text = small_font.render('Player vs Player', True, p.Color('white'))
        screen.blit(pvp_text, pvp_text.get_rect(center=pvp_rect.center))
        
        # Play vs AI (White) Button
        pva_w_hover = pva_w_rect.collidepoint(mouse_pos)
        p.draw.rect(screen, p.Color('#5c5c5e') if pva_w_hover else p.Color('#3c3c3e'), pva_w_rect, border_radius=10)
        pva_w_text = small_font.render('Play vs AI (White)', True, p.Color('white'))
        screen.blit(pva_w_text, pva_w_text.get_rect(center=pva_w_rect.center))

        # Play vs AI (Black) Button
        pva_b_hover = pva_b_rect.collidepoint(mouse_pos)
        p.draw.rect(screen, p.Color('#5c5c5e') if pva_b_hover else p.Color('#3c3c3e'), pva_b_rect, border_radius=10)
        pva_b_text = small_font.render('Play vs AI (Black)', True, p.Color('white'))
        screen.blit(pva_b_text, pva_b_text.get_rect(center=pva_b_rect.center))
        
        # Difficulty Button
        diff_hover = diff_rect.collidepoint(mouse_pos)
        p.draw.rect(screen, p.Color('#5c5c5e') if diff_hover else p.Color('#3c3c3e'), diff_rect, border_radius=10)
        
        if ai_mode == 'easy':
            diff_str = 'Easy (Depth 2)'
        elif ai_mode == 'medium':
            diff_str = 'Medium (Depth 3)'
        elif ai_mode == 'hard':
            diff_str = 'Hard (Depth 4)'
        else:
            diff_str = 'Grandmaster (Stockfish)'
            
        diff_text = small_font.render(f'Difficulty: {diff_str}', True, p.Color('white'))
        screen.blit(diff_text, diff_text.get_rect(center=diff_rect.center))
        
        # Time Button
        time_hover = time_rect.collidepoint(mouse_pos)
        p.draw.rect(screen, p.Color('#5c5c5e') if time_hover else p.Color('#3c3c3e'), time_rect, border_radius=10)
        
        if time_limit == 180:
            time_str = '3 Min (Blitz)'
        elif time_limit == 300:
            time_str = '5 Min'
        else:
            time_str = '10 Min'
            
        time_text = small_font.render(f'Time: {time_str}', True, p.Color('white'))
        screen.blit(time_text, time_text.get_rect(center=time_rect.center))
        
        for event in p.event.get():
            if event.type == p.QUIT:
                p.quit()
                exit()
            elif event.type == p.MOUSEBUTTONDOWN:
                if pvp_hover:
                    if 'game-start' in sounds: sounds['game-start'].play()
                    return True, True, 'easy', time_limit
                elif pva_w_hover:
                    if 'game-start' in sounds: sounds['game-start'].play()
                    return True, False, ai_mode, time_limit
                elif pva_b_hover:
                    if 'game-start' in sounds: sounds['game-start'].play()
                    return False, True, ai_mode, time_limit
                elif diff_hover:
                    if ai_mode == 'easy': ai_mode = 'medium'
                    elif ai_mode == 'medium': ai_mode = 'hard'
                    elif ai_mode == 'hard': ai_mode = 'stockfish'
                    else: ai_mode = 'easy'
                elif time_hover:
                    if time_limit == 180: time_limit = 300
                    elif time_limit == 300: time_limit = 600
                    else: time_limit = 180
        p.display.flip()


def main():
    """Main function which handles user input and updates graphics"""
    global player_one, player_two
    screen = p.display.set_mode((board_width + move_log_panel_width, board_height))
    player_one, player_two, ai_mode, time_limit = main_menu(screen)
    
    if ai_mode == 'easy':
        ChessAI.set_depth = 2
    elif ai_mode == 'medium':
        ChessAI.set_depth = 3
    elif ai_mode == 'hard':
        ChessAI.set_depth = 4
    clock = p.time.Clock()
    screen.fill(p.Color('white'))
    move_log_font = p.font.SysFont('Arial', 14, False, False)
    game_state = ChessEngine.GameState()
    valid_moves = game_state.get_valid_moves()
    move_made = False  # Flag variable for when a move is made
    animate = False  # Flag variable for when a move should be animated
    load_images()
    load_sounds()
    running = True
    square_selected = ()  # Keeps track of the last click by user (tuple: (row, column))
    player_clicks = []  # Keeps track of player clicks (two tuples: ex. [(6, 4), (4, 4)])
    game_over = False
    
    dragging = False
    drag_start_sq = ()
    mouse_x = 0
    mouse_y = 0
    
    suggested_move = None
    
    white_time = time_limit
    black_time = time_limit
    last_time = p.time.get_ticks()
    
    undo_button_rect = p.Rect(board_width + 10, board_height - 60, move_log_panel_width - 20, 50)
    restart_button_rect = p.Rect(board_width + 10, board_height - 120, move_log_panel_width - 20, 50)
    hint_button_rect = p.Rect(board_width + 10, board_height - 180, move_log_panel_width - 20, 50)
    pgn_button_rect = p.Rect(board_width + 10, board_height - 240, move_log_panel_width - 20, 50)

    while running:
        current_time = p.time.get_ticks()
        delta_time = (current_time - last_time) / 1000.0
        last_time = current_time
        
        if not game_over:
            if game_state.white_to_move:
                white_time = max(0, white_time - delta_time)
                if white_time <= 0:
                    game_over = True
            else:
                black_time = max(0, black_time - delta_time)
                if black_time <= 0:
                    game_over = True

        human_turn = (game_state.white_to_move and player_one) or (not game_state.white_to_move and player_two)

        for event in p.event.get():
            if event.type == p.QUIT:
                running = False

            # Mouse handler
            elif event.type == p.MOUSEBUTTONDOWN:
                if not game_over and human_turn:
                    location = p.mouse.get_pos()  # (x, y) location of mouse
                    
                    if undo_button_rect.collidepoint(location):
                        game_state.undo_move()
                        if not (player_one and player_two):
                            game_state.undo_move()
                            
                        valid_moves = game_state.get_valid_moves()
                        move_made = True
                        animate = False
                        game_over = False
                        dragging = False
                        square_selected = ()
                        player_clicks = []
                        
                    elif restart_button_rect.collidepoint(location):
                        player_one, player_two, ai_mode, time_limit = main_menu(screen)
                        if ai_mode == 'easy':
                            ChessAI.set_depth = 2
                        elif ai_mode == 'medium':
                            ChessAI.set_depth = 3
                        elif ai_mode == 'hard':
                            ChessAI.set_depth = 4
                        game_state = ChessEngine.GameState()
                        valid_moves = game_state.get_valid_moves()
                        square_selected = ()
                        player_clicks = []
                        move_made = False
                        animate = False
                        game_over = False
                        dragging = False
                        suggested_move = None
                        white_time = time_limit
                        black_time = time_limit
                        last_time = p.time.get_ticks()
                        
                    elif pgn_button_rect.collidepoint(location):
                        with open("match_history.pgn", "w") as f:
                            f.write('[Event "Casual Game"]\n[Site "Grandmaster Chess"]\n[Date "YYYY.MM.DD"]\n[Round "1"]\n[White "Player 1"]\n[Black "Player 2"]\n[Result "*"]\n\n')
                            log = game_state.move_log
                            for i in range(0, len(log), 2):
                                move_string = f"{i//2 + 1}. {str(log[i])} "
                                if i + 1 < len(log):
                                    move_string += f"{str(log[i+1])} "
                                f.write(move_string)
                        if 'move-self' in sounds: sounds['move-self'].play()
                        
                    elif hint_button_rect.collidepoint(location):
                        # Force AI computation based on the active mode
                        if ai_mode == 'stockfish':
                            suggested_move = ChessAI.find_stockfish_move(game_state, valid_moves)
                        else:
                            suggested_move = ChessAI.find_best_move(game_state, valid_moves)
                            
                        if suggested_move is None:
                            suggested_move = ChessAI.find_random_move(valid_moves)                         
                            
                    elif location[0] < board_width:
                        column = location[0] // sq_size
                        row = location[1] // sq_size
                        if square_selected == (row, column):  # User clicks same square
                            square_selected = ()  # Deselects
                            player_clicks = []  # Clears player clicks
                            dragging = False
                        else:
                            square_selected = (row, column)
                            player_clicks.append(square_selected)  # Appends both 1st and 2nd clicks
                            if len(player_clicks) == 1:
                                piece = game_state.board[row][column]
                                if piece != '--' and piece[0] == ('w' if game_state.white_to_move else 'b'):
                                    dragging = True
                                    drag_start_sq = (row, column)
                                    mouse_x, mouse_y = location
    
                        if len(player_clicks) == 2:
                            move = ChessEngine.Move(player_clicks[0], player_clicks[1], game_state.board)
                            is_valid = False
                            for i in range(len(valid_moves)):
                                if move == valid_moves[i]:
                                    game_state.make_move(valid_moves[i])
                                    move_made = True
                                    animate = True
                                    square_selected = ()  # Resets user clicks
                                    player_clicks = []
                                    dragging = False
                                    is_valid = True
                                    suggested_move = None
                                    break
                            if not is_valid:
                                sounds['illegal'].play()
                            if not move_made:
                                player_clicks = [square_selected]
                                piece = game_state.board[row][column]
                                if piece != '--' and piece[0] == ('w' if game_state.white_to_move else 'b'):
                                    dragging = True
                                    drag_start_sq = (row, column)
                                    mouse_x, mouse_y = location

            elif event.type == p.MOUSEMOTION:
                if dragging:
                    mouse_x, mouse_y = p.mouse.get_pos()

            elif event.type == p.MOUSEBUTTONUP:
                if dragging:
                    location = p.mouse.get_pos()
                    column = location[0] // sq_size
                    row = location[1] // sq_size
                    dragging = False
                    
                    if drag_start_sq != (row, column) and column < dimension:
                        move = ChessEngine.Move(drag_start_sq, (row, column), game_state.board)
                        is_valid = False
                        for i in range(len(valid_moves)):
                            if move == valid_moves[i]:
                                game_state.make_move(valid_moves[i])
                                move_made = True
                                animate = False
                                square_selected = ()
                                player_clicks = []
                                is_valid = True
                                suggested_move = None
                                break
                        if not is_valid:
                            sounds['illegal'].play()

            # Key handlers
            elif event.type == p.KEYDOWN:
                if event.key == p.K_z:  # Undo move when 'z' is pressed
                    game_state.undo_move()
                    if not (player_one and player_two):
                        game_state.undo_move()
                        
                    valid_moves = game_state.get_valid_moves()
                    move_made = True
                    animate = False
                    game_over = False
                if event.key == p.K_r:  # Reset board when 'r is pressed
                    game_state = ChessEngine.GameState()
                    valid_moves = game_state.get_valid_moves()
                    square_selected = ()
                    player_clicks = []
                    move_made = False
                    animate = False
                    game_over = False

        # AI move finder
        if not game_over and not human_turn:
            if ai_mode == 'stockfish':
                AI_move = ChessAI.find_stockfish_move(game_state, valid_moves)
            else:
                AI_move = ChessAI.find_best_move(game_state, valid_moves)
                
            if AI_move is None:
                AI_move = ChessAI.find_random_move(valid_moves)
            game_state.make_move(AI_move)
            move_made = True
            animate = True
            suggested_move = None

        if move_made:
            if animate:
                animate_move(game_state.move_log[-1], screen, game_state.board, clock)
            valid_moves = game_state.get_valid_moves()
            
            if len(game_state.move_log) > 0:
                if game_state.checkmate:
                    game_state.move_log[-1].is_checkmate = True
                elif game_state.in_check:
                    game_state.move_log[-1].is_check = True
            
            # Play sounds based on the state evaluated after the move
            last_move = game_state.move_log[-1]
            if game_state.checkmate or game_state.stalemate:
                if 'game-end' in sounds: sounds['game-end'].play()
            elif game_state.in_check:
                if 'move-check' in sounds: sounds['move-check'].play()
            elif last_move.is_pawn_promotion:
                if 'promote' in sounds: sounds['promote'].play()
            elif last_move.is_castle_move:
                if 'castle' in sounds: sounds['castle'].play()
            elif last_move.is_capture:
                if 'capture' in sounds: sounds['capture'].play()
            else:
                if 'move-self' in sounds: sounds['move-self'].play()
                
            move_made = False
            animate = False

        draw_game_state(screen, game_state, valid_moves, square_selected, move_log_font, dragging, drag_start_sq, suggested_move, white_time, black_time)

        if dragging and drag_start_sq != ():
            drag_piece = game_state.board[drag_start_sq[0]][drag_start_sq[1]]
            screen.blit(images[drag_piece], p.Rect(mouse_x - sq_size // 2, mouse_y - sq_size // 2, sq_size, sq_size))

        if game_state.checkmate or game_state.stalemate or white_time <= 0 or black_time <= 0:
            game_over = True
            if white_time <= 0:
                text = 'Black wins on time'
            elif black_time <= 0:
                text = 'White wins on time'
            elif game_state.stalemate:
                text = 'Stalemate'
            else:
                text = 'Black wins by checkmate' if game_state.white_to_move else 'White wins by checkmate'
            draw_endgame_text(screen, text)

        clock.tick(max_fps)
        p.display.flip()


def draw_game_state(screen, game_state, valid_moves, square_selected, move_log_font, dragging=False, drag_start_sq=(), suggested_move=None, white_time=0, black_time=0):
    """Responsible for all graphics within a current game state"""
    draw_board(screen)  # Draws squares on the board
    highlight_squares(screen, game_state, valid_moves, square_selected, suggested_move)  # Adds highlighting
    draw_pieces(screen, game_state.board, dragging, drag_start_sq)  # Draws pieces on the board
    draw_move_log(screen, game_state, move_log_font)  # Draws the move log
    draw_buttons(screen, move_log_font)
    draw_timers(screen, white_time, black_time, game_state.white_to_move)

def draw_timers(screen, white_time, black_time, white_to_move):
    time_font = p.font.SysFont('Helvetica', 32, True, False)
    
    # Black Timer Top Right
    black_rect = p.Rect(board_width + 10, 10, move_log_panel_width - 20, 50)
    p.draw.rect(screen, p.Color('#404040') if not white_to_move else p.Color('#2d2d2e'), black_rect, border_radius=5)
    if not white_to_move: p.draw.rect(screen, p.Color('yellow'), black_rect, 3, border_radius=5)
    
    b_min, b_sec = int(black_time // 60), int(black_time % 60)
    b_text = time_font.render(f"{b_min:02d}:{b_sec:02d}", True, p.Color('white'))
    screen.blit(b_text, b_text.get_rect(center=black_rect.center))
    
    # White Timer Bottom Right
    white_rect = p.Rect(board_width + 10, board_height - 300, move_log_panel_width - 20, 50)
    p.draw.rect(screen, p.Color('#404040') if white_to_move else p.Color('#2d2d2e'), white_rect, border_radius=5)
    if white_to_move: p.draw.rect(screen, p.Color('yellow'), white_rect, 3, border_radius=5)
    
    w_min, w_sec = int(white_time // 60), int(white_time % 60)
    w_text = time_font.render(f"{w_min:02d}:{w_sec:02d}", True, p.Color('white'))
    screen.blit(w_text, w_text.get_rect(center=white_rect.center))


def draw_buttons(screen, font):
    undo_button_rect = p.Rect(board_width + 10, board_height - 60, move_log_panel_width - 20, 50)
    hover = undo_button_rect.collidepoint(p.mouse.get_pos())
    color = p.Color('#5c5c5e') if hover else p.Color('#3c3c3e')
    
    p.draw.rect(screen, color, undo_button_rect, border_radius=5)
    
    text_object = font.render('Undo Move', True, p.Color('white'))
    text_rect = text_object.get_rect(center=undo_button_rect.center)
    screen.blit(text_object, text_rect)
    
    restart_button_rect = p.Rect(board_width + 10, board_height - 120, move_log_panel_width - 20, 50)
    res_hover = restart_button_rect.collidepoint(p.mouse.get_pos())
    res_color = p.Color('#943e3e') if res_hover else p.Color('#7a3030')
    
    p.draw.rect(screen, res_color, restart_button_rect, border_radius=5)
    
    res_text = font.render('Restart', True, p.Color('white'))
    res_rect = res_text.get_rect(center=restart_button_rect.center)
    screen.blit(res_text, res_rect)
    
    hint_button_rect = p.Rect(board_width + 10, board_height - 180, move_log_panel_width - 20, 50)
    hint_hover = hint_button_rect.collidepoint(p.mouse.get_pos())
    hint_color = p.Color('#4c6b8a') if hint_hover else p.Color('#3b536b')
    
    p.draw.rect(screen, hint_color, hint_button_rect, border_radius=5)
    
    hint_text = font.render('Hint', True, p.Color('white'))
    hint_rect = hint_text.get_rect(center=hint_button_rect.center)
    screen.blit(hint_text, hint_rect)
    
    pgn_button_rect = p.Rect(board_width + 10, board_height - 240, move_log_panel_width - 20, 50)
    pgn_hover = pgn_button_rect.collidepoint(p.mouse.get_pos())
    pgn_color = p.Color('#4a7856') if pgn_hover else p.Color('#385c41')
    
    p.draw.rect(screen, pgn_color, pgn_button_rect, border_radius=5)
    
    pgn_text = font.render('Export PGN', True, p.Color('white'))
    pgn_rect = pgn_text.get_rect(center=pgn_button_rect.center)
    screen.blit(pgn_text, pgn_rect)


def draw_board(screen):
    """Draw squares on the board using a chess.com colouring pattern"""
    for row in range(dimension):
        for column in range(dimension):
            colour = colours[((row + column) % 2)]
            p.draw.rect(screen, colour, p.Rect(column * sq_size, row * sq_size, sq_size, sq_size))


def highlight_squares(screen, game_state, valid_moves, square_selected, suggested_move=None):
    """Highlights square selected, last move made, and valid moves"""
    # Highlights requested Hint
    if suggested_move is not None:
        start_row, start_col = suggested_move.start_row, suggested_move.start_column
        end_row, end_col = suggested_move.end_row, suggested_move.end_column
        
        # Transparent Light Blue Marker Overlay
        hint_surf = p.Surface((sq_size, sq_size))
        hint_surf.set_alpha(100)
        hint_surf.fill(p.Color('lightblue'))
        
        screen.blit(hint_surf, (start_col * sq_size, start_row * sq_size))
        screen.blit(hint_surf, (end_col * sq_size, end_row * sq_size))
        
    # Highlights selected square and valid move dots
    if square_selected != ():
        row, column = square_selected
        if game_state.board[row][column][0] == ('w' if game_state.white_to_move else 'b'):  # Clicks on own piece
            s = p.Surface((sq_size, sq_size))
            s.set_alpha(70)  # Transperancy value; 0 transparent; 255 opaque
            s.fill(p.Color('yellow'))
            screen.blit(s, (column * sq_size, row * sq_size))
            
            # Show dots for valid moves
            for move in valid_moves:
                if move.start_row == row and move.start_column == column:
                    dot_surface = p.Surface((sq_size, sq_size), p.SRCALPHA)
                    p.draw.circle(dot_surface, (0, 0, 0, 50), (sq_size // 2, sq_size // 2), sq_size // 6)
                    screen.blit(dot_surface, (move.end_column * sq_size, move.end_row * sq_size))

    # Highlights last move
    if len(game_state.move_log) != 0:
        last_move = game_state.move_log[-1]
        start_row, start_column = last_move.start_row, last_move.start_column
        end_row, end_column = last_move.end_row, last_move.end_column
        s = p.Surface((sq_size, sq_size))
        s.set_alpha(70)
        s.fill(p.Color('yellow'))
        screen.blit(s, (start_column * sq_size, start_row * sq_size))
        screen.blit(s, (end_column * sq_size, end_row * sq_size))


def draw_pieces(screen, board, dragging=False, drag_start_sq=()):
    """Draws pieces on the board using the current GameState.board"""
    for row in range(dimension):
        for column in range(dimension):
            if dragging and drag_start_sq == (row, column):
                continue
            piece = board[row][column]
            if piece != '--':  # Add pieces if not an empty square
                screen.blit(images[piece], p.Rect(column * sq_size, row * sq_size, sq_size, sq_size))


def draw_move_log(screen, game_state, font):
    """Draws move log to the right of the screen"""
    move_log_area = p.Rect(board_width, 0, move_log_panel_width, move_log_panel_height)
    p.draw.rect(screen, p.Color('#2d2d2e'), move_log_area)
    move_log = game_state.move_log
    move_texts = []
    for i in range(0, len(move_log), 2):
        move_string = f'{i // 2 + 1}. {str(move_log[i])} '
        if i + 1 < len(move_log):  # Makes sure black has made a move
            move_string += f'{str(move_log[i + 1])} '
        move_texts.append(move_string)

    move_per_row = 2
    padding = 70
    line_spacing = 2
    text_y = padding
    for i in range(0, len(move_texts), move_per_row):
        text = ''
        for j in range(move_per_row):
            if i + j < len(move_texts):
                text += move_texts[i + j]
        text_object = font.render(text, True, p.Color('whitesmoke'))
        text_location = move_log_area.move(padding, text_y)
        screen.blit(text_object, text_location)
        text_y += text_object.get_height() + line_spacing


def animate_move(move, screen, board, clock):
    """Animates a move"""
    delta_row = move.end_row - move.start_row  # Change in row
    delta_column = move.end_column - move.start_column  # Change in column
    frames_per_square = 5  # Controls animation speed (frames to move one square)
    frame_count = (abs(delta_row) + abs(delta_column)) * frames_per_square

    for frame in range(frame_count + 1):  # Need +1 to complete the entire animation

        #  Frame/frame_count indicates how far along the action is
        row, column = (move.start_row + delta_row*frame/frame_count, move.start_column + delta_column*frame/frame_count)

        # Draw board and pieces for each frame of the animation
        draw_board(screen)
        draw_pieces(screen, board)

        # Erases the piece from its ending square
        colour = colours[(move.end_row + move.end_column) % 2]
        end_square = p.Rect(move.end_column * sq_size, move.end_row * sq_size, sq_size, sq_size)
        p.draw.rect(screen, colour, end_square)

        # Draws a captured piece onto the rectangle if a piece is captured
        if move.piece_captured != '--':
            if move.is_en_passant_move:
                en_passant_row = move.end_row + 1 if move.piece_captured[0] == 'b' else move.end_row - 1
                end_square = p.Rect(move.end_column * sq_size, en_passant_row * sq_size, sq_size, sq_size)
            screen.blit(images[move.piece_captured], end_square)

        # Draws moving piece
        screen.blit(images[move.piece_moved], p.Rect(column * sq_size, row * sq_size, sq_size, sq_size))

        p.display.flip()
        clock.tick(60)  # Controls fame rate per second for the animation


def draw_endgame_text(screen, text):
    font = p.font.SysFont('Helvetica', 32, True, False)
    text_object = font.render(text, True, p.Color('gray'), p.Color('mintcream'))
    text_location = p.Rect(0, 0, board_width, board_height).move(board_width/2 - text_object.get_width()/2,
                                                                 board_height/2 - text_object.get_height()/2)
    screen.blit(text_object, text_location)

    # Creates a shadowing effect
    text_object = font.render(text, True, p.Color('black'))
    screen.blit(text_object, text_location.move(2, 2))


if __name__ == '__main__':
    main()
