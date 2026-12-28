import AnchorGuidedInference.Basic

namespace AnchorGuidedInference

/-- Todo candidato objetivo presente en `xs` sobrevive al filtrado por un ancla dura. -/
theorem target_survives_hard_anchor {α : Type} (a : HardAnchor α) (xs : List α) (x : α)
    (hx : x ∈ xs) (ht : a.target x) :
    x ∈ filterByAnchor a xs := by
  unfold filterByAnchor
  exact List.mem_filter.mpr ⟨hx, a.sound x ht⟩

/-- El filtrado por ancla dura nunca aumenta la cardinalidad de la lista. -/
theorem filter_length_le {α : Type} (a : HardAnchor α) (xs : List α) :
    (filterByAnchor a xs).length ≤ xs.length := by
  unfold filterByAnchor
  exact List.length_filter_le a.keep xs

/-- Fail-closed: la aceptación implica estrictamente `VerifierOutcome.accept`. -/
theorem fail_closed_accept_iff (r : VerifierOutcome) :
    isAccepted r = true ↔ r = VerifierOutcome.accept := by
  cases r <;> simp [isAccepted]

end AnchorGuidedInference
