# At least nine distinct distances from one vertex of every strictly convex 18-gon or 19-gon

*A computer-assisted proof for two cases of [Erdős problem #982](https://www.erdosproblems.com/latex/982). Research note, 12 December 2026.*

## The claim

For a finite planar set $S$, write
$$
 D_S(p)=\{\,|p-q|:q\in S,\ q\ne p\,\},\qquad
 f(n)=\min_{S}\max_{p\in S}|D_S(p)|,
$$
where $S$ ranges over the vertex sets of strictly convex $n$-gons.
Lengths count once per vertex, irrespective of how often they occur there.

**Theorem.** $f(18)=f(19)=9$.

We prove the lower bound at 18 by contradiction. Geometry reduces a
hypothetical counterexample to seven distributions of vertices between
three supporting contacts. Each is excluded by a written argument and
checked Boolean refutations. The proof uses 90 files containing 2,285,662
reverse-unit-propagation additions, including their final empty clauses.
A separate 12-addition lemma in the distribution $(6,5,4)$ is optional.

Deletion gives the lower bound at 19. If $z$ is removed, each remaining
$p$ lies outside $\operatorname{conv}(S\setminus\{p\})$, hence also outside
$\operatorname{conv}(S\setminus\{p,z\})$. The remaining vertices are
therefore extreme. A vertex seeing at least nine distances among the 18
retains them upon reinsertion. A regular $n$-gon of radius $R$ has
exactly $\lfloor n/2\rfloor$ distances at every vertex, the distinct
chord lengths $2R\sin(\pi j/n)$ for $1\le j\le\lfloor n/2\rfloor$.
This gives the matching upper bounds.

The all-$n$ conjecture is outside the result. The proof concerns distinct
vertices of a strictly convex polygon, with straight Euclidean distances.
There is no assumption of generic position on circles, distinct side
lengths, a unique supporting triple, or a symmetry of the polygon.

## 1. Why the seven distributions exhaust the problem

Assume every vertex of a strictly convex planar 18-gon determines at most
eight distances. All its vertices are extreme points. In particular no
three are collinear, since the middle one would be a convex combination
of the other two. Any subsequence of vertices taken in boundary order is
again in strictly convex position in that order. From a vertex $P$ all
other rays lie in its interior angle of size less than $\pi$ including
its boundary rays. They occur in the boundary order starting just after
$P$, as follows from the common orientation of the ordered triangles.
This ray-order fact will justify every use of angular containment.

### The smallest enclosing disk

The maximum distance to the finite vertex set is continuous in the
centre and tends to infinity at infinity, so it has a minimum. Its
radius $R$ is positive. Fix a minimizing centre $K$ and call a vertex at
distance $R$ a contact. The centre lies in the convex hull of the contacts.
Otherwise strict separation provides a vector $v$ with
$(P-K)\cdot v>0$ for every contact $P$. For sufficiently small $t>0$,
$$
 |P-K-tv|^2=R^2-2t(P-K)\cdot v+t^2|v|^2<R^2.
$$
All other vertices remain strictly inside by finiteness and positive
slack, contradicting minimality.

Choose a smallest subset of the contacts expressing $K$ as a convex
combination. All coefficients are positive. Affine dependence would
allow adjustment along a nonzero relation of coefficient sum zero,
preserving $K$ and all nonnegativities until one coefficient vanishes.
Thus there are at most three contacts in the subset. One is impossible
since $R>0$. Two put $K$ at the midpoint of a diameter. Three give a
noncollinear triangle strictly containing $K$. This handles a centre
on an edge of the contact hull and allows arbitrarily many additional
contacts.

### Chain monotonicity and the diameter case

A chord through two vertices separates the two open polygon chains into
opposite open half-planes whenever both are nonempty. This follows from
the orientation of every ordered triangle. For a supporting triangle the
third contact is on the same side of each chord as $K$, since the three
coefficients are positive. Thus the chain avoiding the third contact lies
in the smaller circular segment, regardless of how many further contacts
it contains. Each corresponding circle arc is shorter than a semicircle.
All three support angles are acute by the inscribed angle theorem. For
a diameter either half-disk can be used.

Write the chord endpoints as $O=(-a,0),E=(a,0)$ and the centre as
$(0,-b)$, where $a>0,b\ge0$. In the segment $y\ge0$ the disk condition
is $x^2+y^2+2by\le a^2$, hence $x^2+y^2\le a^2$. The segment lies in
the disk on diameter $OE$. At an intermediate vertex $Z$ of the chain,
$\angle OZE\ge90^\circ$. If $U,Z,V$ occur in this order on the closed
chain, $\angle UZV$ contains $\angle OZE$ by ray order. The cosine rule
gives
$$
                 UV>\max(UZ,ZV). \tag{C}
$$
This remains strict when the angle is right. Thus the distances from
either endpoint strictly increase along the chain.

A diameter through two contacts would put at least eight of the other
sixteen vertices on one side, with none on the chord. The eight distances
to these vertices and the diameter itself are distinct by (C), impossible.
This rules out every antipodal pair. A strictly enclosing support triangle
therefore exists. Each of its three open chains has at most seven vertices
by (C), and their counts sum to 15. These counts omit precisely the three
chosen vertices, including all other vertices even if they are contacts.

### Ordering the counts

Choosing the first contact and direction acts on the three chains by
cyclic shifts and reversal, which realize all six permutations. Sort
the counts $u\ge v\ge w$. For $u=7$ one has $v+w=8$ and $4\le v\le7$.
For $u=6$ one has $v+w=9$ and $5\le v\le6$. For $u=5$ both others must
be 5. No smaller $u$ works. Each case can be labelled by contact indices
$0,u+1,u+v+2$ on the 18-cycle.

| Open-chain counts | Supporting indices | Required files | RUP additions |
|---|---|---:|---:|
| $(7,7,1)$ | $0,8,16$ | 1 | 170 |
| $(7,6,2)$ | $0,8,15$ | 1 | 2,180 |
| $(7,5,3)$ | $0,8,14$ | 1 | 8,413 |
| $(7,4,4)$ | $0,8,13$ | 1 | 5,362 |
| $(6,6,3)$ | $0,7,14$ | 6 | 106,883 |
| $(6,5,4)$ | $0,7,13$ | 6 | 839,541 |
| $(5,5,5)$ | $0,6,12$ | 74 | 1,323,113 |

The separate labelling check in the archived audit18.py tests all 153
pairs and 816 triples of cyclic positions. Of the triples, 168 meet the
chain-count bounds. This finite check concerns the indices alone.
The geometric proof above supplies the existence of the supporting triple.

## 2. Passing from geometry to a Boolean assignment

In each row $P$, order the distinct positive distances and embed them
strictly increasingly into $\{0,\ldots,7\}$. This is possible even for a
row with fewer than eight distances. Equal lengths in that row always
receive the same rank $r_P(X)$, with distinct lengths receiving distinct
ranks. Where the top levels are required for $k$ distinct distances,
choose $8-k,\ldots,7$. A rank number in one row carries no scale in another.

Use Boolean literals $H(P,X,t)$ for $r_P(X)\ge t$, $1\le t\le7$, and
$L(P,X,Y)$ for $PX<PY$. Ties make both strict comparisons false. The
2,142 thresholds and 4,896 comparisons have direct truth conditions.
Indeed $L(P,X,Y)$ holds just when some $t$ satisfies
$H(P,Y,t)\land\neg H(P,X,t)$. This characterization also handles the
end ranks 0 and 7, and requires no intermediate rank to occur.
The input auditor checks the threshold and comparison clauses on all
rank pairs. In a triangle all three sides possess a common weak order,
even though they are compared at different vertices. The three-side
clauses (T) are checked on all three-level assignments, which suffice
for every weak order.

For cyclic $X,P,Q,Y$, splitting the two diagonals at their interior
intersection and applying strict triangle inequalities yields
$$
 XQ+PY>XP+QY,\qquad PX<PY\ \text{or}\ QY<QX. \tag{Q}
$$
Strictness follows because the intersecting lines are distinct.
The clauses use order consequences of (Q), together with (C) and (T).

### A common five-point rule

For $O,Z,E,T,Y$ in either cyclic direction, with $O,E$ successive chosen
contacts and $Z$ strictly in their cap chain, we use
$$
 OT\le OZ,\quad OT\le OY\quad\Longrightarrow\quad EZ<ET. \tag{R+}
$$
The points are distinct. Either $T$ or $Y$ may be the third contact.
At any disk point strictly to one side of the chord, the chord subtends
at least the inscribed angle on that side. To see it, extend the ray from
$O$ through the point to the circle. At an interior point the exterior
angle theorem gives a strict inequality, and on the circle there is
equality. Thus $\angle OZE+\angle OYE\ge\pi$ by supplementary boundary
angles, and $\angle OZE\ge\pi/2$ by (C)'s disk argument.

If $ET\le EZ$, the formula for $\cos\angle OTE$ has numerator
$OT^2+ET^2-OE^2$ no larger than the nonpositive numerator for
$\cos\angle OZE$ and positive denominator $2\,OT\,ET$ no larger than
its counterpart. Hence $\angle OTE\ge\angle OZE$. Yet $OT\le OY$
gives $\angle OTY\ge\angle OYT>\angle OYE$, with the strict step by
ray order. At $T$ the ray to $O$ is between those to $E,Y$, forcing
$\angle ETY>\pi$. This proves (R+) even for weak premises.

The older four-case rule uses $Y$ equal to the third contact and imposes
the extra premise $OT\le OE$. It follows immediately. All 548 such
four-literal clauses in those four inputs contain a complete (R+) clause.

### Acute angles and diagonal directions

Where used, an acute-angle literal is true exactly when the actual
angle in question is less than $90^\circ$. If its opposite side is
no longer than another side, it is acute, since a nonacute angle has
a uniquely longest opposite side. A contained sector of an acute sector
is acute by ray order. The four interior angles of a convex quadrilateral
sum to $360^\circ$ and cannot all be acute. These are necessary implications on the literals.

For the last two $(6,5,4)$ orders, take cyclic $X,P,Y,Q$ and write $I$
for the intersection of $XY,PQ$. Either pair
$$
 (PY\ge PX,\ QX\ge QY)\quad\text{or}\quad
 (XQ\ge XP,\ YP\ge YQ)
$$
implies
$$
 2(Y-X)\cdot(Q-P)=PY^2+QX^2-PX^2-QY^2\ge0.
$$
The ray $IP$ is opposite to $Q-P$, while $IY$ is parallel to $Y-X$ in
the same direction. Therefore $\angle PIY=\angle QIX\ge90^\circ$.
The two remaining angles in each of the nondegenerate triangles $PIY,QIX$
are strictly acute, even when the dot product is zero. They are
$\angle QPY,\angle PYX,\angle PQX,\angle QXY$ respectively.
The implementation takes two of these implications per premise pair,
in both diagonal orientations. The audit decodes each of the 24,480
clauses by identifying the two opposite-side matchings and checking
that the consequent is a base angle on a side with positive square.

## 3. Exhausting the seven distributions

Only necessity is required. Each hypothesized polygon supplies an
assignment to a refuted formula. A satisfying assignment to a weaker
subset of clauses would have no automatic geometric interpretation.

### The four cases with a seven-vertex open chain

There is one formula for each of the first four rows of the table.
The rank definitions, (C), (Q), (T) and the weaker consequence of (R+)
suffice. Their proofs have no side-order or symmetry hypotheses.
See CERTIFICATES.md in the lead component.

### Two equal seven-step chains, $(6,6,3)$

Let $A=0,B=7,C=14$. Two refutations exclude $CA\ge CB$ and $BC<BA$.
Reversing the labelling by $i\mapsto14-i\bmod18$ is available because
the chain sizes are equal. It exchanges $A,C$ and fixes $B$. Applying
the exclusions in both labellings gives $BA=BC>CA$. Put $D=BA$ and
$t_i=d(B,i)$ at the remaining vertices $i=15,16,17$.

Each seven-step arm at $B$ omits one rank in $0,\ldots,7$. The two
increasing rank lists are componentwise comparable, so choose the left
one to be at least the right when the reversal is free. A refutation
with that convention forces $t_{16}<D$. If either outer value exceeds
$D$, call its vertex 15. The seven entries of each arm must now coincide
termwise because at least one of the eight levels is above both arms.
The same convention holds automatically, and a second refutation excludes
this possibility.

If both outer values equal $D$, the four points $14,15,17,0$ in order
after $B$ are all at distance $D$ from $B$. Applying (Q) to $6,B,x,y$
for each ordered pair among them makes their distances from vertex 6
strictly decrease. Three are therefore strictly above $d(6,0)$, already
the last of six increasing distances to $5,4,3,2,1,0$. This gives nine.
If exactly one outer value equals $D$, name it 15. Otherwise orient so
$t_{15}\ge t_{17}$. In both cases $D$ is largest at $B$, so it can be
assigned rank 7. Two more refutations apply without a left-arm convention.
See ISOSCELES.md and CASE663.md. The row check covers 23,199 weak orders,
of which 307 require the double-tie argument.

### Three unequal chains, $(6,5,4)$

Take $A=0,B=7,C=13$. Here $B$ is where the two longest chains meet,
and the direction from $A$ to $B$ traverses the longest chain. This
fixes the labels. There is no further reversal. Write $a=BC,b=CA,c=AB$.
These lengths have no presumed order. The six hypotheses below are the
complete lists of additional comparisons for their respective formulas.

| Proof | Condition | First covered orders | Clauses | Additions |
|---|---|---:|---:|---:|
| long-vs-short | $c\le b$ | 8 | 104,045 | 37,488 |
| ca | $c<a$ | 1 | 104,045 | 18,002 |
| tie | $b<a=c$ | 1 | 116,323 | 96,919 |
| short-reversed | $a<b<c$ | 1 | 116,322 | 48,922 |
| short-tied | $a=b<c$ | 1 | 140,803 | 256,737 |
| ordered | $b<a<c$ | 1 | 140,802 | 381,473 |

The first two exclusions leave $b<c$ and $a\le c$. If $a=c$ the third
applies. Otherwise $c$ is uniquely largest, and the three comparisons
between $a,b$ give the last three rows. This covers the 13 weak orders,
including the all-equal case. The first two conditions can overlap.
The audit tests the actual unit literals of all six formulas on every
order, including the overlaps.

The common 104,044 clauses impose the rank rules, (C), (Q), (T) and
(R+). The last four inputs also use 12,276 acute-angle clauses and
the last two use the diagonal implications. The optional endpoint lemma,
arm alignments and search-specific rank choices impose no hypotheses on
these six proofs. See CASE654.md for the extra structural observations.

### Three six-step chains, $(5,5,5)$

A separate 35-addition proof establishes a conditional rule for this
distribution. For an interior $Z$ on the cap $OE$ and any $T$ on the
opposite open chain,
$$ OZ<OT\quad\text{or}\quad EZ<ET. \tag{D} $$
To reduce a failure, $T$ cannot be the third contact $F$, because the
cosine comparison in (R+) would make its support angle nonacute. Exchange
endpoints and reverse if needed to have $O,Z,E,T,F$ in order. Rule (R+)
then gives $OF<OT\le OZ<OE$. Both arms at $O$ have six steps. These
four ranks are necessarily $5,6,6,7$, and $Z$ is the fifth step.
At $E$ the rank of $EZ$ is at most 2, so $T$ lies among the first three
steps towards $F$. In the labels $O=0,E=6,F=12$ this gives $Z=5$,
$T\in\{7,8,9\}$ and $d(6,7)\le d(6,5)$. The preliminary clauses
require one and the same $T$ to satisfy both failed comparisons.
This necessary condition is refuted before any sorting
of the support lengths. Thus (D) applies to all cap chains. It would be
false without the distance budget.

Now choose $A=0,B=6,C=12$ with $AB\ge AC\ge BC$, possible because all
six relabellings are available. At $A$ a proper subinterval of the rays
to the $BC$ chain subtends less than $60^\circ$. At a point $p$ on the
opposite chain to $AB$, $\angle ApB\ge\angle ACB\ge60^\circ$, so strict
extensions exceed $60^\circ$. The endpoint pair itself is excluded
from these strict tests. The cosine rule gives $xy<px$ for
$\angle xpy<60^\circ$ and $px\ge py$, and $xy>px$ for
$\angle xpy>60^\circ$ and $px\le py$. These comparisons and the acute
implications above are used. Further, for cyclic $p,q,x,y$, (Q) gives
$px\le py\Rightarrow qx<qy$. At a first neighbour $q$ of a contact $p$
the next contact already has rank at least 4 after five steps.
A nondecreasing subsequence beginning there in row $p$ transfers to
strict increases at $q$. If $e$ is the next contact and $t_k$ the
$k$th subsequent member of the subsequence, then
$4\le r_q(e)\le7-k$ and $r_q(t_k)\ge4+k$. Thus there is room for at
most three further steps. Top-aligning the contact rows occupies ranks 2 through 7 and makes
use of rank 0 imply use of rank 1, since every arm has six steps.

Each directed arm endpoint has rank 5, 6 or 7. For each of the 13 weak
orders of the sides there are three choices of rank pair at each contact,
giving 351 labelled tuples before relabelling. The 73 representatives
cover these tuples under the six contact permutations. They consist of
10 equilateral, 18 in each of the two isosceles types and 27 scalene
cases. Only when all six endpoint ranks are 6 is an extra convention
needed. Each arm then omits one level among 0 through 5. Moving an arm
with smallest omission to the forward arm at 0 makes its ranks
componentwise largest, allowing ties. All permutations remain available
in this case. No equality of corresponding distances is inferred.

The checks expand the actual representative literals back over the
351 tuples and all 46,656 omission words. See the six-case COVERAGE.md
and the balanced component's BALANCED.md for the full input audit.

## 4. What the certificates establish

A proposed clause is checked by assuming every literal false and deriving
a contradiction using unit propagation on earlier clauses. Each accepted
addition therefore follows from the input. The final addition in every
proof is the empty clause, implying unsatisfiability. Search heuristics
and intermediate guesses are unnecessary for replay. Since every possible
counterexample would satisfy a refuted input, the seven distributions
are all impossible. This proves the claimed lower bound at 18. $\square$

The reduction uses the minimum-disk approach of
[Chen, §§2–4](https://aixiv.online/html/2612.02227v2) and the order
consequences of the diagonal inequality also used in
[Lee's solver](https://github.com/Paulee314/erdos982/blob/07ca6bead9ba0cfb62247b214625413a524b2c12/code/e982lib.py#L116-L121).
No computational theorem for a smaller size is a premise. This report
makes no priority claim. It depends on written mathematics, the translation
to the input formulas and executable proof checks. It is not a
theorem-prover formalization. The verification receipt below identifies
the archived proof files and replay procedure.

---

# Verification receipt · 12 December 2026 UTC

The two component archives listed below are the exact replay inputs.
Both full component commands ran here as an unprivileged user on the
same low-priority logical core. No SAT solver was run during integration.

## Completed verification

| Component | RUP files | Additions | Wall time | Peak resident size reported by GNU time |
|---|---:|---:|---:|---:|
| Six-distribution replay | 84 | 1,446,121 | 17 min 17 s | 335,052 KiB |
| Unequal-chain replay | 7 | 839,553 | 12 min 10 s | 429,712 KiB |

The clocks include a short period of sharing one CPU. They are observations,
not runtime guarantees. The second row includes an optional 12-addition
endpoint lemma. The main theorem uses 90 files, with 2,285,662 additions.
The final order $CA<BC<AB$ contributed 381,473 additions on the 140,802
input clauses with SHA-256
`fb7687497a0bde5191ddb026d28f3fe3bd6f8a317fbc96e6e26db7bac898adc1`.
It required 34,590,464 unit or conflict checks.

* The six-case command ran from its sealed export. The four older RUP
  counts, all six $(6,6,3)$ counts and the complete 74-file balanced
  transcript agree with the inventory. Comparisons of timed transcripts
  discard only the Java elapsed-seconds fields. The 35-step balanced
  prerequisite was checked by both readers and is counted once.
* The final component command ran on a fresh extraction. All seven
  input hashes and all seven counts of additions and verified reasons
  agree with receipts.json, including the final trimmed file. The reason
  counts sum to 72,612,463. This replay used the supplied Java reason
  generator and Python unit checker. It did not repeat the optional
  slower Python-only propagation. Every extracted file was compared with
  the archive after replay.
* The separate geometry check decodes both
  orientations of the diagonal clauses and evaluates all six actual
  lists of comparison assumptions on every weak support order. Its
  six formula hashes agree with the replay and the supplied receipts.
  Its output is about necessary geometric conditions and case coverage.
* The common launcher invokes the two commands sequentially and runs
  the geometry check between them. The packaging test invokes the
  launcher in audit-only mode after clean extraction. The full proof
  transcripts are from the two component invocations above.

## Transcript SHA-256

| File | SHA-256 |
|---|---|
| six.txt | `cb47cc8d9e8bc0b550f184cb719e0f849c9ef06f5882353a4f84411b84fbd2c2` |
| case654.txt | `79cf81c1fd0a7139effc9ec1dcf4b80cf4849d167fe1aa125428b87c907d217e` |
| geometry.txt | `a1a85114bff9014ea267a6246de928d0257ced96511904365856619ac8fa15f0` |

The audit is local. It does not imply external peer review or a formal
kernel check. The report above states the mathematical result
and its limitations.

## Archive identities and replay

This overview contains the written argument and receipt. The original
source, raw proofs and detailed transcripts are in the full archive,
which is not included in this initial public snapshot. All identifiers below are SHA-256
digests of exact file bytes.

| File | SHA-256 |
|---|---|
| erdos982-18-19-a4715cc.tar | `c8fd6dd0505e03dd66bdb72d2f893fdc2a027d33b4fdcacecfae09710d6fc3e6` |
| erdos982-six-365df0f.tar | `2903db699bf0d1597512e033c3ef135d6180cc6a2b203febb8dcc4aae5d534f1` |
| erdos982-case654.tar.gz | `ffed8a0aded99fb76a675539fe1f1b73df4fd657c5e44ae357eef237dc93bcf1` |
| erdos982-7ca83f8.tar.gz | `50ce2dcf430b95ee9342d24f5fddf7faaa084f0efb7788c766e19792d4aec1fe` |
| balanced-555.tar.gz | `59a0d21c78fca97d0a6ed2b4eb9bcd75f8d7a3b97a493ee2a1a81531db6b57a7` |

The first file (63,897,600 bytes) contains the next two, unchanged.
The six-distribution tar in turn contains the last two. The integration
source commit is `a4715ccc4dc554255018d769c388197cae844a09`. After extracting the first tar, run the following in its top-level
directory using Python 3.12+ and a Java 17+ JDK with a writable temporary
directory.

    python3 -B -S verify.py

The shorter option --audit-only skips certificate propagation. Replaying
requires no SAT package or network. A reader must still check the written
geometry and the interpretation of the generated formulas. The proof
is computer-assisted and has not been formally verified in a proof assistant.
