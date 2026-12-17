# Nested vertex lane persistence — 2026-12-13

Fresh executed iam_nested_vertex_lane_audit.py, importing unchanged paired_fold_audit.py. Prior recursive substrate audit research/IAM_scalar_prefix.py reviewed; its original fivefold ZIP dependency was not available in this runtime. This new test uses actual nearest-neighbor two-step paths, not an assertion that the old 625-prefix archive was replayed.

## Construction
Let G=2I, S={u in G: Re(u)=phi/2}, |S|=12. Every directed nearest edge uniquely factors (q,qu) with q in G, u in S. A resident edge field x therefore supports twelve independently populated child vertex fields f_u(q)=x(q,qu). Each child carries a local 120-vertex domain. This is a reinterpretation of the existing 1440 symbols, not an increase in storage or a full child ring/edge/holonomy field.

There exist three shortest two-step paths from sorted identity 119 to vertex 99, via 76,80,83 respectively. At equal depth and assigned common scalar band, endpoint-only selectors alias; their distinct native first relative directions separate the tested child labels. This is a specific depth-two example, not a universal ancestry code.

For T(q)=gqh, define R(u)=h^-1 u h. Then T(qu)=T(q)R(u). All 480 clocks checked for covariance and bijectivity of all 1440 locations. Co-moving child labels and local vertices preserve payload, with no need to copy child state. Construct four native vertex cycles, each length 30; in each cycle pull relative direction back by R^-t. This gives 48 cyclic lanes of 30 symbols. Runtime stores one packed parent edge integer; each tick is a fixed mask-and-shift rotation. Fixed geometry chart and current phase are control, not additional child payload. Writes replace one selected coefficient. Independent logical oracle is test-only. Binary uses 1440 bits; ternary implementation uses 2880 bits (two per trit), not the ideal entropy coding width.

## Executed persistence tests
One representative H30 clock, binary and ternary, all twelve child vertex fields simultaneously populated, 500000 ticks per field. Two same-endpoint path labels tested with different payloads at identical local registration; periodic overwrite of one while reading the other; four additional randomly selected writes at each write boundary. Full-field checkpoints throughout. Actual output:
```
same endpoint, same depth, distinct paths [(119, 76, 99), (119, 80, 99), (119, 83, 99)]
clock covariance 480 all 1440 locations each
field 2 parent packed bits 1440 child vertex fields 12 ticks 500000 checks 73440 random writes 2004 alias isolation checks 501 PASS
field 3 parent packed bits 2880 child vertex fields 12 ticks 500000 checks 73440 random writes 2004 alias isolation checks 501 PASS
```
All pass. Native covariance for all 480, live run one clock only. No actual inter-holonomy seam or original recursive prefix schedule tested. No separate per-child runtime backing arrays, but the parent packed edge field explicitly stores every payload symbol. Fixed chart tables and runtime scratch exist. This realizes twelve vertex-only child fields in one known edge space, not twelve full 5232-symbol groups and not extra capacity. A parent with N independent p-ary symbols and no extra varying state cannot hold more than N independent p-ary payload symbols, by cardinality; reuse of selectors alone cannot evade this. A full recursive group needs additional independently variable native state, e.g. demonstrated radial coefficient or fiber degrees, and its physical cost. Next test higher-order native product fields and eligible seam transitions, with alias checks and explicit state accounting. Source/log supplied in chat; existing files unchanged.
