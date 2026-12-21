<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Rock Paper Scissors</title>
  <style>
    :root { color-scheme: dark; }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh ;
      display: grid;
      place-items: center;
      font-family: system-ui, sans-serif;
      background: linear-gradient(135deg, #17142e, #31255f);
      color: white;
    }
    .game {
      width: min(92vw, 520px);
      text-align: center;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 24px;
      padding: 28px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
    }
    h1 { margin: 0 0 20px; }
    .score { display: flex; justify-content: space-around; margin-bottom: 18px; }
    .score span { display: block; font-size: 2rem; font-weight: 800; }
    .choices { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
    button {
      border: 0;
      border-radius: 16px;
      padding: 18px 8px;
      font-size: 2.2rem;
      cursor: pointer;
      background: #f1efff;
      transition: transform 0.15s, background 0.15s;
    }
    button:hover { transform: translateY(-3px); background: #fff; }
    button:active { transform: translateY(0); }
    #result { min-height: 30px; margin: 20px 0 8px; font-size: 1.25rem; font-weight: 700; }
  </style>
</head>
<body>
  <main class="game">
    <h1>Rock Paper Scissors</h1>
    <div class="score">
      <div>You<span id="player-score">0</span></div>
      <div>CPU<span id="cpu-score">0</span></div>
    </div>
    <div class="choices">
      <button data-choice="rock" aria-label="Choose rock">✊</button>
      <button data-choice="paper" aria-label="Choose paper">✋</button>
      <button data-choice="scissors" aria-label="Choose scissors">✌️</button>
    </div>
    <p id="result">Choose your move</p>
  </main>

  <script>
    const choices = ["rock", "paper", "scissors"];
    let playerScore = 0;
    let cpuScore = 0;

    document.querySelectorAll("button").forEach((button) => {
      button.addEventListener("click", () => play(button.dataset.choice));
    });

    function play(playerChoice) {
      const cpuChoice = choices[Math.floor(Math.random() * choices.length)];
      let message;

      if (playerChoice === cpuChoice) {
        message = `Both chose ${playerChoice}. It's a tie!`;
      } else if (
        (playerChoice === "rock" && cpuChoice === "scissors") ||
        (playerChoice === "paper" && cpuChoice === "rock") ||
        (playerChoice === "scissors" && cpuChoice === "paper")
      ) {
        playerScore++;
        message = `${playerChoice} beats ${cpuChoice}. You win!`;
      } else {
        cpuScore++;
        message = `${cpuChoice} beats ${playerChoice}. CPU wins!`;
      }

      document.querySelector("#player-score").textContent = playerScore;
      document.querySelector("#cpu-score").textContent = cpuScore;
      document.querySelector("#result").textContent = message;
    }
  </script>
</body>
</html>
