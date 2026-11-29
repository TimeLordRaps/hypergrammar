"""
Hyperordinality
Scaffold stub for: ./scaffolds/hyperordinality/

This scaffold implements the deterministic verification targets
specified in hyperordinality of the hypergrammar prerequisites.

- Implement hyperordinal_class(alpha) -> frozenset: returns the ~-equivalence class [α]_~ of an ordinate
- Implement loop_depth(alpha) -> int|str: loop-depth of α (steps of □-application needed to reach α from □; "limit" for limit ordinates)
- Implement cofinal_breadth(alpha) -> int: |[α]_~| as a proxy for ~ breadth / cofinality
- Implement is_box_fixedpoint(alpha, box_fn) -> bool: True if α ~ box_fn(α) (ε₀-style fixed point in the □-loop)
- Implement hyperordinary_level(H, op) -> int: classify a hyperordinary structure (H, ○) as Level I, II, or III
- Produce artifact: hyperordinal_topology.md: ~ as open-set topology over ordinates, with cofinality = ~ breadth
"""

# TODO: implement functions listed above.
# hyperordinal class: all ordinates α' with α' ~ α (same continuation capacity at the ~ level).
# loop_depth: finite ordinals have integer depth; ω has depth "ω" (first limit depth).
# ε₀ is the first ordinate α satisfying α ~ □(α) — the first ordinatic □-fixed-point.
# hyperordinary levels: I = (H,○) closed under ○; II = with htopology; III = with □-fixed-point substructure.
# Artifact files should be written to ./scaffolds/hyperordinality/.

if __name__ == "__main__":
    raise NotImplementedError(
        "hyperordinality scaffold is a stub. Implement TODOs above before running."
    )
