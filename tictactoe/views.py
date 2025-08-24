from django.shortcuts import render

def tictactoe_view(request):
    # أول مرة: نجهز الشبكة 3x3 فاضية
    if 'board' not in request.session:
        request.session['board'] = [['' for _ in range(3)] for _ in range(3)]
        request.session['turn'] = 'X'

    board = request.session['board']
    turn = request.session['turn']
    winner = None

    if request.method == 'POST':
        move = request.POST.get('move')
        if move:
            i, j = int(move[0]), int(move[1])
            if board[i][j] == '':
                board[i][j] = turn
                # بدّل الدور
                request.session['turn'] = 'O' if turn == 'X' else 'X'

        # فحص الفوز
        lines = board + [list(col) for col in zip(*board)]  # الصفوف + الأعمدة
        lines += [[board[i][i] for i in range(3)], [board[i][2-i] for i in range(3)]]  # الأقطار
        for line in lines:
            if line[0] and line.count(line[0]) == 3:
                winner = f"Player {line[0]} wins!"
                request.session.flush()  # نبدأ من جديد

    # هنا نجهز الصفوف واحد واحد
    context = {
        'row0': list(enumerate(board[0])),
        'row1': list(enumerate(board[1])),
        'row2': list(enumerate(board[2])),
        'winner': winner
    }
    return render(request, 'tictactoe/index.html', context)