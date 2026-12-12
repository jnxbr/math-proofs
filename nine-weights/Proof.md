# Nine weights have minimum 161, with a unique sorted minimizer

For nine positive real weights, require all 512 labeled subset sums, including the empty sum, to be pairwise at least one apart. We minimize the largest weight.

**Computer-assisted proof.** Sort the weights increasingly. We classify solutions with \(x_9=161\). A smaller solution could be scaled to this maximum with every gap strictly greater than one.

Write \(s_m\) for the sum of a mask, \(\bar m\) for its complement and \(y_m=s_m-s_{\bar m}=2s_m-\sum_i x_i\). Define
\[
 L=\{m:y_m\le-161\},\qquad U=\{m:y_m<161\}.
\]
Thus \(U\) omits precisely the complements of \(L\). The open middle \(U\setminus L\) consists of \(b\) complementary pairs. Its physical length is 161, so \(2b-1<161\) and \(b\le80\).

Each prefix is an ideal under deleting an index or replacing it by a smaller absent index. Split \(L\) by absence or presence of index 9 into eight-index ideals \(A,B\), stripping 9. Then \(A\) contains exactly one mask of each complementary pair on eight bits, since it is the lower half of the residual sums and ties are forbidden. Thus \(|A|=128\), \(|B|=128-b\ge48\), and deletion or replacement of 9 gives
\[
 B\subseteq\{m\in A:m\cup\{i\}\in A \text{ for every }i\le8\}.
\]
Enumerate \(A\) by choosing one member of each undecided complementary pair and closing downwards, rejecting conflicts. Enumerate \(B\) by trying all sequences of maximal deletions from the displayed ideal with strictly decreasing deleted mask numbers (index 1 is the low bit). Each permissible subideal occurs because this numerical order extends the partial order. There are 2,470 self-dual choices for \(A\), 40 admitting a sufficiently large \(B\), and 668 pairs.

Require \(x_1\ge1\) and successive singleton gaps at least one. On maximal masks of \(L\) require \(y\le-161\), strengthened to \(-162\) without index 9. On maximal masks of \(U\) require \(y\le161\), strengthened to \(160\) with index 9. The weak bound is a relaxation. The strengthenings use the unit gap between residual complements.

For \(j=b,b-1,\ldots,1\), branch on the largest remaining sum in \(U\). Try every maximal \(m\notin L\) whose complement remains in \(U\), impose
\[
 y_m\ge2j-1,\qquad s_m-s_n\ge1\quad\text{for every other maximal mask }n,
\]
and delete \(m\) from \(U\). Indeed, the true next mask has rank \(256+j\) and its complement rank \(257-j\), counting the empty set first. Each new maximal mask is an immediate predecessor of \(m\), separated by a singleton inequality. These branches therefore include every realizable order.

With the eight free variables real, the replay checks **72,964,648** contradictions by nonnegative integer combinations of active inequalities written as nonnegative forms, with all variable coefficients zero and a strictly negative constant. Only one complete upper middle order survives. In that order the gaps from rank \(r\) to \(r+1\) give the following comparisons after common indices are canceled. Strings denote sums of indexed weights.

| \(r\) | gap | multiplier |
|---:|---|---:|
|259|\(8-7\)|48|
|260|\(9-8\)|57|
|265|\(67-59\)|15|
|268|\(78-69\)|25|
|290|\(345-289\)|2|
|271|\(456-389\)|4|
|281|\(567-489\)|8|
|258|\(1234-689\)|1|
|327|\(2345-1689\)|1|

The weighted sum is identically \(x_9\). The multipliers are positive and sum to 161, so all nine gaps equal one. Rows 2, 1, 4, 3, 7, 6, 5, 8 successively determine \(x_8,\ldots,x_1\), giving
\[
 (77,117,137,148,154,157,159,160,161).
\]
Repeatedly appending a translated copy of the current list, starting from the singleton list containing zero, verifies 512 distinct integer sums with minimum gap one. This proves existence and uniqueness and precludes scaling up any smaller solution.
