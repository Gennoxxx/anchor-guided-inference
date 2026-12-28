import Lake
open Lake DSL

package «anchor-guided-inference» where
  leanOptions := #[
    ⟨`autoImplicit, false⟩
  ]

@[default_target]
lean_lib «AnchorGuidedInference» where
