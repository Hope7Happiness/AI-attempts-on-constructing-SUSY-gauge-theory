# Review of the all-order coincidence bound

16 December 2026, Li Botao (李博滔), operator. OpenAI Codex GPT-6
`/root/minor_review`, independent internal AI review of
[the all-order proof](augment.md). [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.

I accept (1)–(5) for the original thermal half overlap at every fixed
even order. The gain comes from comparing the dimension of a candidate
low subspace with the number of sites, instead of trying to exclude a
single low vector on an arbitrarily large site set.

* For a vector of mixed chirality the two squared norms add because
  $D^*D=(D+D^*)/2$ commutes with chirality. Thus the variational
  argument is valid also on the mixed span constructed later.
  The two sides of the trace contradiction per site are $2738/25$
  and at most $96$. The temporal seam changes no squared block norm.
* Every new vector can be constructed from an earlier list chosen at
  that step. A common chain is unnecessary. In each earlier list the
  original line of every still unvisited site is present and stays
  when the moving slot is deleted. Consequently the pairing with
  each future original pivot is zero. At a visited pivot the two
  complex components have squared sum at least $\tau_i$, so choosing
  their unit direction proves the stated triangular determinant
  bound in ordinary complex coordinates. Restricting to the visited
  set preserves every tested pivot. At most $6k$ line components
  remain inside the old set but outside this restriction. The squared
  norm bound outside the old set instead uses the sum over new sites.
  Both are essential in obtaining $20/10^6<1/2000$ on the whole span.
* A move from a duplication never deletes its original site. Removing
  an opposite partner afterwards can lose at most that partner's site.
  The maximum at degree $k-2$ is taken over the exact remaining
  support. After summing by supports, the three multiplicities are
  $q+1$, one and at most $V$. In the last case the change in the
  repetition count is one. This gives $V N^{-3}$ before restoring
  the physical factor $x_b^2$ and also applies at $q=1,k=2$.
  The factors from ordered lists are bounded by $(6k)^k$, independent
  of the lattice size.

I also ran `python3 -I -B check_visibility.py` on the shared moving-line
and tree inputs. It returned 1700 quaternionic cofactor checks, 35145
mesh comparisons and 349019710593278412800 closed walks. The span
and support estimates are analytic arguments. The degree-dependent
constants do not provide control in a growing volume or a uniform
bound on separated readings.

I reran `python3 -I -B check_augment.py` with Python 3.14.3.
It returned 22500 threshold comparisons, 439817 exchange paths,
1981 support multiplicities and 3096 quadratic trace fixtures.
