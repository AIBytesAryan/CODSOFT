
This project is **Task 2** of my **CodSoft AI Internship (October Batch B56)**.  
It’s a Python-based **Tic-Tac-Toe game** where a human plays against an **unbeatable AI** that uses the **Minimax algorithm** for decision-making.

---

## 🔧 Technologies Used
- **Python 3**
- **math** module → for representing infinity values (`math.inf`)
- **Functions & Recursion** → to simulate future game states
- **Minimax Algorithm** → for the AI’s optimal move selection
- **Console Input/Output** → to interact with the user

---

## 🧩 Features
✅ Human vs AI gameplay in terminal  
✅ AI always plays optimally – never loses  
✅ Detects win, draw, or invalid moves  
✅ Simple, beginner-friendly Python structure  

---

## 📚 How the Minimax Algorithm Works
1. The AI (O) simulates every possible move.  
2. It assigns scores for outcomes:   
   - +1 → AI wins  
   - -1 → Human wins  
   -  0 → Draw  
3. During recursion:  
   - AI (maximizing) tries to get the highest score.  
   - Human (minimizing) tries to reduce it.  
4. The AI chooses the move that leads to the best possible score.