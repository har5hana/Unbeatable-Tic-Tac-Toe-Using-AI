from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

board = [" " for _ in range(9)]

def winner(board):
    patterns = [(0,1,2),(3,4,5),(6,7,8),
                (0,3,6),(1,4,7),(2,5,8),
                (0,4,8),(2,4,6)]
    for a,b,c in patterns:
        if board[a]==board[b]==board[c] and board[a]!=" ":
            return board[a]
    if " " not in board:
        return "tie"
    return None

def minmaxalgo(board, is_ai_turn):
    best = -100 if is_ai_turn else 100
    result = winner(board)
    if result == "O":
        return 1
    if result == "X":
        return -1
    if result == "tie":
        return 0

    if is_ai_turn:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minmaxalgo(board, False)
                board[i] = " "
                best = max(best, score)
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minmaxalgo(board, True)
                board[i] = " "
                best = min(best, score)
        return best

def aiturn(board):
    best = -100
    bestans = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minmaxalgo(board, False)
            board[i] = " "
            if score > best:
                best = score
                bestans = i
    board[bestans] = "O"

@app.route("/")
def index():
    return render_template("index.html", board=board)

@app.route("/move", methods=["POST"])
def move():
    global board
    data = request.get_json()
    user_pos = int(data["position"])
    
    if board[user_pos] == " ":
        board[user_pos] = "X"
        if winner(board) is None:
            aiturn(board)
    
    result = winner(board)
    return jsonify({"board": board, "result": result})

@app.route("/reset")
def reset():
    global board
    board = [" " for _ in range(9)]
    return jsonify({"board": board, "result": None})

if __name__=="__main__":
    if __name__ == "__main__":
        app.run(host="0.0.0.0", port=5000)

