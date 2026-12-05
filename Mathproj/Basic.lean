import Mathlib

/-- There are infinitely many primes: for every `n` there is a prime `p ≥ n`. -/
example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := Nat.exists_infinite_primes n

/-- A small proof by tactics. -/
theorem sq_add_sq_ge (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

#eval (Finset.range 10).sum id
