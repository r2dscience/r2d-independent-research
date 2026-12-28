/-
  R²D Evaluation 007. Independent proofs about finite compatibility.
  Copyright © 2026 Josh E. Baker. All rights reserved.
  The numerical inputs from the paper appear only as explicit hypotheses.
-/
import Std
namespace R2D.Evaluation007

variable {A B R : Type}

def profile (fits : A → B → Prop) (x : A) := fun y => fits x y

theorem can_replace (fits : A → B → Prop) (x y : A) :
    profile fits x = profile fits y ↔ ∀ b, fits x b ↔ fits y b := by
  constructor
  · exact fun h b => Iff.of_eq (congrFun h b)
  · exact fun h => funext fun b => propext (h b)

theorem compatible_read (fits : A → B → Prop) (read : A → R) :
    (∃ t : R → B → Prop, ∀ x y, fits x y ↔ t (read x) y) ↔
    ∀ x x', read x = read x' → profile fits x = profile fits x' := by
  constructor
  · rintro ⟨t,h⟩ x x' e
    apply (can_replace _ _ _).mpr
    intro y
    rw [h x y,h x' y,e]
  · intro h
    refine ⟨fun r b => ∃ x, read x = r ∧ fits x b, ?_⟩
    intro x b
    exact ⟨fun hx => ⟨x,rfl,hx⟩,fun ⟨k,hk,yes⟩ => ((can_replace _ _ _).mp (h k x hk) b).mp yes⟩

inductive Tone | X | Y | Z deriving DecidableEq
open Tone
def tones := [X,Y,Z]
def legal (w : List Tone) := tones.all (fun t => w.contains t)
def endings (p : List Tone) := tones.filter fun t => legal (p ++ [t])
def triples := tones.flatMap fun i => tones.flatMap fun j => tones.map fun k => [i,j,k]
def words := triples.flatMap fun x => tones.map fun y => x ++ [y]

/-- Replacing one omitted position is possible if the remaining three
can be completed. Here the order of the three does not affect legality. -/
def passesThree (w : List Tone) :=
  (List.range 4).all (fun i => !(endings (w.eraseIdx i)).isEmpty)

theorem fourth_place :
    endings [X,X,Y] = [Z] ∧ endings [X,Y,Z] = [X,Y,Z] ∧ endings [X,X,X] = [] := by decide

theorem incompatible_whole :
    passesThree [X,X,Y,Y] = true ∧ legal [X,X,Y,Y] = false := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 3000000 in
theorem complete_counts :
    words.length = 81 ∧ (words.filter legal).length = 36 ∧
    (words.filter passesThree).length = 54 ∧
    (words.filter (fun w => passesThree w && !(legal w))).length = 18 := by decide

theorem count_breakdown :
    (triples.filter (fun w => (endings w).length == 0)).length = 3 ∧
    (triples.filter (fun w => (endings w).length == 1)).length = 18 ∧
    (triples.filter (fun w => (endings w).length == 3)).length = 6 := by decide

/-- Inclusion-exclusion bounds on any list of records. -/
theorem overlap (rs : List A) (p q : A → Bool) :
    (rs.filter p).length + (rs.filter q).length ≤
      rs.length + (rs.filter (fun x => p x && q x)).length := by
  induction rs with
  | nil => simp
  | cons x xs ih =>
    cases hp : p x <;> cases hq : q x <;>
      simp [List.filter_cons,hp,hq] <;> omega

theorem reported_bounds (rs : List A) (joint low changed : A → Bool)
    (n : rs.length = 80) (a : (rs.filter joint).length = 70)
    (b : 40 ≤ (rs.filter low).length) (c : (rs.filter changed).length = 67) :
    30 ≤ (rs.filter (fun x => joint x && low x)).length ∧
    57 ≤ (rs.filter (fun x => joint x && changed x)).length ∧
    17 ≤ (rs.filter (fun x => joint x && low x && changed x)).length := by
  have h1 := overlap rs joint low
  have h2 := overlap rs joint changed
  have h3 := overlap rs (fun x => joint x && low x) changed
  omega

/-- A discrete tangent to choose-two at 35 and 36. -/
theorem two_pairs (n : Nat) : 70*n ≤ n*(n-1) + 1260 := by
  have h : (0:Int) ≤ (n-35 : Int)*(n-36 : Int) := by
    by_cases e : n ≤ 35
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact Int.mul_nonneg (by omega) (by omega)
  have hh : (0:Int) ≤ (n:Int)*n - 36*n - (35*n-1260) := by
    simp only [Int.sub_mul, Int.mul_sub] at h
    omega
  cases n with
  | zero => decide
  | succ n =>
    simp only [Nat.add_sub_cancel, Int.natCast_add, Int.natCast_one,
      Int.add_mul, Int.mul_add, Int.mul_one, Int.one_mul] at *
    simp only [Nat.add_mul,Nat.one_mul]
    have q : ((n:Nat) : Int) * n = ((n*n : Nat) : Int) := by simp
    omega

theorem sum_bound (ns : List Nat) :
    70 * ns.sum ≤ (ns.map (fun n => n*(n-1))).sum + 1260 * ns.length := by
  induction ns with
  | nil => simp
  | cons n ns ih =>
    have hx := two_pairs n
    simp only [List.sum_cons,List.map_cons,List.length_cons]
    omega

theorem pair_bound (others : List Nat) (size : others.length = 51)
    (count : others.sum = 1819) :
    2 * 47825 ≤ 181 * 180 + (others.map (fun n => n*(n-1))).sum := by
  have := sum_bound others
  omega

theorem crossed_comparison (a b c d : Int) :
    d-a = (c-a)+(d-c) ∧ (d-b)-(c-a) = (d-c)-(b-a) := by omega

end R2D.Evaluation007
