# Gauge write support optimality — 2026-12-13

Continuation of IAM_GLOBAL_CROSS_DIAMOND_INTERFERENCE.md. Fresh local script iam_gauge_write_support.py, with unchanged previous graph and selective-write audits. GF(2), GF(3), 1440 directed nearest-neighbor edge field. We distinguish minimizing changed underlying edge registrations from minimizing observable interference: gauge-equivalent writes necessarily have identical complete comparative effects, so cannot reduce that interference at fixed target global comparative state.

## Kernel minimum weight

The previous exact global rank established kernel K={gradient f + c}. The directed edge graph is the symmetric doubling of the 12-regular native adjacency graph. Exact adjacency characteristic polynomial:
x^25 (x-12)(x-3)^16 (x+2)^36 (x+3)^16 (x²-6x-36)^4 (x²-4x-16)^9.
All nontrivial eigenvalues <10. For a vertex set of size s<=60, the undirected cut size is at least (12-lambda2)s(120-s)/120 > 2s(120-s)/120. Thus s>=9 implies cut >15. For 2<=s<=8 the elementary degree bound s(13-s)>15. A cut of size <=15 must be a singleton or complement. A nonconstant potential of directed gradient weight <=30 must have each nonempty level-set cut <=15, so has just two levels, one singleton (three nonempty levels would require an intermediate-size level). Its gradient has exactly 24 nonzero directed entries. Singleton potential realizes that weight. For nonzero c in GF3, opposite-edge sums equal 2c !=0, so weight >=720. In GF2, c=1 requires at least one nonzero undirected edge per native triangle; exact 1200 triangles, five per undirected edge, so weight >=480 directed entries. Thus minimum nonzero kernel weight is 24 in both fields, and every nonzero kernel element of weight <=30 is a singleton gradient.

## Optimality of the existing fifteen-coordinate writes

For each of the 20 identity-rooted four-tick endpoints and both fields, reconstruct the same earlier 15 single-edge write directions. Exact maximum number of these support edges incident to any vertex is THREE in every schedule. Every increment has support <=15. If a gauge-equivalent representation of weight <= original exists, their difference has weight <=30. If nonzero it must be a singleton gradient, whose weight is 24 and whose overlap with the original support is <=3. The alternative weight is at least original weight+24-2*3=original+18, a contradiction. Consequently the earlier writes are uniquely minimum-support global comparative representatives for ALL 2^15 or 3^15 possible increments per schedule, not merely unit writes. No payload enumeration needed by proof. Left translations and native clock covariance transfer this support result. This does not imply minimal latency or actual gate availability. Zero increment has the zero representative.

## Blocked edge alternate

For any unit edge update e_(q,r), add gradient of the unit potential at q: the original edge cancels and the remaining 23 incident directed edges have coefficients +/-1. All global path contrasts are preserved. This is an exact minimal-support alternative if the original edge is prohibited: any alternative must differ by a nonzero kernel vector of weight >=24, hence must have >=23 nonzero entries. The destination potential of opposite sign offers another 23-edge alternative. This preserves comparative differences, not necessarily pinned absolute route totals or common-core edge values. Tested all 1440 directed edge locations in both fields. The 23-edge operation is a mathematical rerouting of a write representation, not a demonstrated simultaneous chronological transfer.

## Execution
Fresh executed script and raw log supplied in chat. Exact SymPy polynomial/root checks, native triangle multiplicities, prior write support reconstruction across 40 schedules, 2880 alternate unit edge checks.
Raw output:
adjacency characteristic polynomial x**25*(x - 12)*(x - 3)**16*(x + 2)**36*(x + 3)**16*(x**2 - 6*x - 36)**4*(x**2 - 4*x - 16)**9
schedule maximum incident support census {(2, 3): 20, (3, 3): 20}
all 40 schedules; alternate edge writes 2880 PASS

Next: actual time/edge eligibility. Given a forbidden-edge set F, equivalent update x+gradient f+c must satisfy f(v)-f(u)=-x(u,v)-c on F. For each possible c, integrate on components of the underlying forbidden-edge graph, rejecting inconsistent cycle sums (and opposite-direction constraints); then choose component offsets to minimize permitted support or satisfy pinned registers. This is a proposed exact feasibility method, not tested against the original six-pentlet chronology. No physical alpha, new storage or hardware inference. Existing files untouched.
