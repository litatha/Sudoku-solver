import streamlit as st
import pandas as pd

# -------------------------
# Sudoku Solver Algorithm
# -------------------------
def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    return True

def solve_sudoku(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve_sudoku(board):
                            return True
                        board[row][col] = 0
                return False
    return True


# -------------------------
# Streamlit App
# -------------------------
st.title("🟪 Sudoku Solver")

grid = []
for i in range(9):
    cols = st.columns(9)
    row = []
    for j in range(9):
        val = cols[j].number_input(
            "",
            min_value=0, max_value=9,
            value=0,
            key=f"{i}-{j}"
        )
        row.append(val)
    grid.append(row)

if st.button("Solve Sudoku"):
    board = [row[:] for row in grid]  # copy grid
    if solve_sudoku(board):
        st.success("Sudoku berhasil diselesaikan!")

        solved_df = pd.DataFrame(board)
        input_df = pd.DataFrame(grid)

        # -------- highlight angka hasil solver --------
        def highlight_new_df(data, orig):
            styles = pd.DataFrame("", index=data.index, columns=data.columns)
            for i in range(9):
                for j in range(9):
                    if data.iloc[i, j] != 0 and orig.iloc[i, j] == 0:
                        styles.iloc[i, j] = "color: purple; font-weight: bold;"
                    else:
                        styles.iloc[i, j] = "color: black;"
            return styles

        styled = solved_df.style.apply(
            highlight_new_df, orig=input_df, axis=None
        )

        # -------- border 3x3 tebal + hilangin header --------
        def thick_borders(data):
            styles = pd.DataFrame("", index=data.index, columns=data.columns)
            for i in range(9):
                for j in range(9):
                    border_style = ""
                    if j % 3 == 0:
                        border_style += "border-left: 2px solid black;"
                    if i % 3 == 0:
                        border_style += "border-top: 2px solid black;"
                    if j == 8:
                        border_style += "border-right: 2px solid black;"
                    if i == 8:
                        border_style += "border-bottom: 2px solid black;"
                    styles.iloc[i, j] = border_style
            return styles

        styled = styled.apply(thick_borders, axis=None)

        styled = styled.set_table_styles(
            [
                {"selector": "td", "props": "border: 1px solid lightgray; text-align: center;"},
                {"selector": "th", "props": "display:none;"},
            ]
        )

        st.write(styled.to_html(), unsafe_allow_html=True)

    else:
        st.error("Sudoku tidak bisa diselesaikan 😢")
