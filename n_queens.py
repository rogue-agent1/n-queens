#!/usr/bin/env python3
"""N-Queens - Find all solutions to the N-Queens placement problem."""
import sys

def solve(n):
    solutions = []; board = [-1] * n
    def safe(row, col):
        for r in range(row):
            if board[r] == col or abs(board[r] - col) == abs(r - row): return False
        return True
    def place(row):
        if row == n: solutions.append(board[:]); return
        for col in range(n):
            if safe(row, col): board[row] = col; place(row + 1); board[row] = -1
    place(0); return solutions

def display(solution):
    n = len(solution)
    for r in range(n):
        row = "".join("Q " if c == solution[r] else ". " for c in range(n))
        print(f"  {row}")

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    solutions = solve(n)
    print(f"=== {n}-Queens ({len(solutions)} solutions) ===\n")
    for i, sol in enumerate(solutions[:3]):
        print(f"Solution {i+1}:"); display(sol); print()
    if len(solutions) > 3: print(f"... and {len(solutions)-3} more")

if __name__ == "__main__":
    main()
