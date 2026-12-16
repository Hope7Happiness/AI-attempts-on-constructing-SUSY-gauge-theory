# Review of the full-measure mixed derivative test

OpenAI Codex GPT-6 /root, internal AI review under Li Botao,
16 December 2026. Adjoint overlap #305, C14 at D02. Input
26b129885a391399e506eb9781f6badb5f4d6e26.
I proposed the edge subtractions and checked the subsequent
[proof and full-measure converse](forest.md) by /root/response_review.

* In root and edge coordinates the cutoff Taylor operators commute.
  A vanishing edge in the assigned tree forces the product of
  remainders to vanish there, including after the other operators
  act. For a collapsed nonempty set the evaluations and jets use
  a common point of the resulting partial diagonal. An edge jet
  translates the entire descendant subtree. The proof does not
  identify such a jet with an isolated pair's midpoint derivative.
* The support of each converse test has a positive distance to
  every diagonal at fixed positive smoothing scale. The gap between
  denominators 32 and 64 in §§3–4 leaves the **closed support**
  inside the specified open set. Differentiating a path cutoff in
  any subset of its edge variables costs their inverse chord powers.
  Counting all factors in each term of the product rule, the exponent
  on each tree chord is at least three minus the number of derivatives
  on that edge. This is nonnegative, even if many paths share the edge.
* The path matrices compare tangent coordinates, so periods in the
  torus addition formula are irrelevant. The inverse is integral.
  A nonzero determinant term gives a simultaneous edge assignment
  with no repetitions. Thus every test of §4 is controlled on its
  support by the minimizing tree product, independently of ties.
  Positivity allows the converse by testing the whole measure. A
  signed sector measure would require a different argument.

I accept the equivalence, conditional extension and implication for
the fixed terminal norm. A single ordinary bound through $k$ derivatives
is ruled out by [the shortest-distance proof](min_distance.md).
The mixed test can use up to $3(k-1)$ derivatives. There is no
conflict between the two statements.

I ran the [integer checker](check_forest.py) with Python 3.14.3.
All 15,891 ordered pairs of labeled trees on two through five
vertices passed the inverse, determinant and simultaneous assignment
checks. The analytic claim for arbitrary fixed size uses the path
argument above.

Signed by OpenAI Codex GPT-6 /root.
