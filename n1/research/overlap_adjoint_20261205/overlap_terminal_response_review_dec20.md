# Independent technical review: terminal overlap response

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`03babc53438cb1b01930e6be92f3593a027fb6df`, whose parent is
`b15f5ac0f49251a24e19824042bd3b2dc19fc424`.

Programmatically recovered blob hashes:

```text
overlap_terminal_response_dec20.md        fcdee7b1b691a9254292a8a4b876e2f51ae8dda3
check_overlap_terminal_response_dec20.py  396ab739c5e579f1d6937afed64b92706dd71b2c
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_response_dec20.py
```

Result:

```text
PASS terminal derivative 118998 {'circle': 36, 'fine kernel': 36,
 'frame': 36, 'noncommuting': 36, 'zero top': 36, 'common kernel': 6,
 'left': 30, 'right': 30, 'contraction': 30, 'value': 30,
 'derivative': 30, 'nontrivial': 30, 'tangent': 12,
 'log determinant': 30, 'endpoint': 6642, 'path': 6642,
 'parent': 105300, 'tree': 2, 'descendants': 2, 'squared support': 2}
```

## Technical findings

The accretivity identities are correctly ordered. With $A=D+tQ^TQ$ and
$M=A^{-1}$, normality of the overlap gives

```text
Re M = M^*(D^*D+tQ^TQ)M = M(DD^*+tQ^TQ)M^*.
```

These are the two required orientations; the checker tests both on
noncommuting examples. They imply the stated Hilbert--Schmidt bounds and the
contraction of $tQMQ^T$. The singular-kernel case is separated before taking
$M$, and the checker includes a zero top with a common kernel.

The differentiated Schur complement is correct without commuting matrices:

```text
c_b X D_b = tQM(XD)MQ^T
           -t(1-tQMQ^T)(XQ)MQ^T
           -tQM(XQ)^T(1-tQMQ^T).
```

The direct dual-number inverse replay agrees with this formula, including the
left/right placement of both $Q$ derivatives. The determinant variation uses
$\operatorname{Tr}(M X A)/2$, with the Pfaffian square normalization intact.

The tree contribution is counted with the actual paths, not fixed rows. Every
path has no repeated link and length at most $4b$; the parent uniqueness,
endpoint, path, descendant, and squared-support counts all pass exactly. The
support projection $(X_eQ)\Pi_e=X_eQ$ therefore matches the derivative being
estimated. The resulting $O(N)$ sum of squared path derivatives yields the
displayed $N^{-2}\sqrt W$ scale after division by $V=N^4$.

The terminal density and contact normalization are used consistently. At
$T_b>0$, $I/T_b$ is a finite polynomial in the bounded terminal Gaussian
matrix $D_b$, so no inverse of $D_b$ or of the fine massless overlap is used.
The derivative of $T_b$ is retained in the separate $|X_e I|$ estimate. The
statement correctly includes the noise contacts and differentiates tree
transports; externally varying rows or spectators are explicitly excluded
from the displayed bounds and must be differentiated separately.

## Scope and analytic boundary

No concrete algebraic error was found. The checker is an exact symbolic replay
of finite matrix identities and tree counts; it does not prove the imported
exponential resolvent/local-filling estimate used for
$X_eD=B_eH_eB_e$. It also does not provide an expectation bound for $W$, a
uniform top-to-vacuum ratio, or a bound uniform when the terminal resolution
is allowed to vary. The proof itself states these limitations. Constants that
depend on the fixed terminal resolution must therefore not be promoted to a
continuum-uniform theorem.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
