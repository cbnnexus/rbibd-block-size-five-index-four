import Lean

/- Standalone finite check with Lean 4.9.0. The two native_decide proofs
   depend on Lean's evaluator and compiler. No external data are read. -/
namespace Fives

abbrev Block := List Nat
abbrev Round := List Block
abbrev Schedule := List Round

-- Exactly one occurrence in a round, counting labels even within blocks.
def partition (v : Nat) (r : Round) : Bool :=
  let points := r.join
  r.length == v / 5 &&
  (r.all fun b => b.length == 5 && b.all (fun x => x < v)) &&
  ((List.range v).all fun x => (points.filter (· == x)).length == 1)

-- Collect all blocks through x, counting every occurrence. For each other
-- point y count its appearances in this list. To test simplicity, check
-- that each block is contained in exactly one block through x, itself.
def atPoint (v x : Nat) (star : List Block) : Bool :=
  ((List.range v).all fun y =>
    x == y || (star.filter (fun b => b.contains y)).length == 4) &&
  (star.all fun b => (star.filter (fun c => b.all (fun z => c.contains z))).length == 1)

def simpleRBIBD (v : Nat) (s : Schedule) : Bool :=
  let blocks := s.join
  s.length == v - 1 &&
  s.all (partition v) &&
  ((List.range v).all fun x => atPoint v x (blocks.filter (fun b => b.contains x)))

-- State the result with quantifiers. Each element of s.join is a block
-- occurrence. Equality of two blocks is insensitive to point order.
def IsSimpleRBIBD (v : Nat) (s : Schedule) : Prop :=
  s.length = v - 1 ∧
  (∀ r ∈ s, r.length = v / 5 ∧
    (∀ b ∈ r, b.length = 5 ∧ ∀ x ∈ b, x < v) ∧
    (∀ x ∈ List.range v, (r.join.filter (· == x)).length = 1)) ∧
  (∀ x ∈ List.range v,
    let blocks := s.join.filter (fun b => b.contains x)
    (∀ y ∈ List.range v, x ≠ y → (blocks.filter (fun b => b.contains y)).length = 4) ∧
    (∀ b ∈ blocks, (blocks.filter (fun c => b.all (fun z => c.contains z))).length = 1))

theorem sound (v : Nat) (s : Schedule) (h : simpleRBIBD v s = true) :
    IsSimpleRBIBD v s := by
  simp [IsSimpleRBIBD, simpleRBIBD, partition, atPoint, List.all_eq_true, and_assoc] at h ⊢
  refine ⟨h.1, h.2.1, ?_⟩
  intro x hx
  have point := h.2.2 x hx
  exact ⟨fun y hy ne => (point.1 y hy).resolve_left ne, point.2⟩

-- m is both the period and the label for the fixed point.
def develop (m : Nat) (fixed reps : Round) (powers : List Nat) : Schedule :=
  let orbitBlocks := reps.bind fun b =>
    powers.map fun u => b.map fun x => (u * x) % m
  (List.range m).map fun t =>
    (fixed ++ orbitBlocks).map fun b =>
      b.map fun x => if x = m then m else (x + t) % m

def s160 := develop 159
  [[1,52,76,136,159], [0,14,92,110,155], [23,53,83,107,158], [4,49,67,106,145]]
  [[59,117,118,124,127], [8,20,21,77,144], [36,58,68,114,129],
   [28,56,69,75,149], [34,41,111,139,140], [46,79,96,108,113],
   [57,62,66,103,130]]
  [1,76,52,136]

def s190 := develop 189
  [[0,16,25,169,189], [21,42,80,89,125], [40,105,139,147,157],
   [43,63,79,88,126], [44,84,116,134,168]]
  [[1,90,124,159,163], [7,72,93,118,182], [68,110,128,142,166],
   [55,65,122,183,185], [22,50,54,112,141], [8,20,95,96,103],
   [47,152,162,165,176], [12,51,74,100,153], [87,123,138,154,160],
   [26,53,85,115,161], [4,9,75,77,82]]
  [1,37,46]

theorem exists_160 : ∃ s, IsSimpleRBIBD 160 s := by
  exact ⟨s160, sound 160 s160 (by native_decide)⟩

theorem exists_190 : ∃ s, IsSimpleRBIBD 190 s := by
  exact ⟨s190, sound 190 s190 (by native_decide)⟩

#print axioms exists_160
#print axioms exists_190
end Fives
