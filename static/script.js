const cells = document.querySelectorAll(".cell");
const message = document.getElementById("message");
const resetBtn = document.getElementById("resetBtn");


cells.forEach(cell => {
    cell.addEventListener("click", () => {
        const index = cell.getAttribute("data-index");

        fetch("/move", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ position: index })
        })
        .then(response => response.json())
        .then(data => {
            updateBoard(data.board);

            if (data.result === "X") {
                message.textContent = "You win! 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉";
            } 
            else if (data.result === "O") {
                message.textContent = "AI wins 🤖🤖🤖🤖🤖🤖🤖🤖🤖🤖";
            } 
            else if (data.result === "tie") {
                message.textContent = "tie 😝😝😝😝😝😝😝😝😝😝";
            } 
            else {
                message.textContent = "Your turn (X)";
            }
        });
    });
});


resetBtn.addEventListener("click", () => {
    fetch("/reset")
        .then(response => response.json())
        .then(data => {
            updateBoard(data.board);
            message.textContent = "Your turn (X)";
        });
});


function updateBoard(board) {
    cells.forEach((cell, index) => {
        cell.textContent = board[index];
    });
}
