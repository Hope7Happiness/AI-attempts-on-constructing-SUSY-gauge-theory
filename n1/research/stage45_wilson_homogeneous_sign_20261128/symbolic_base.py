import sympy as s

Q=s.Rational
I=s.I
Id=s.eye(3)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
p0=s.Matrix([2,0,0,Q(3,2)])
alpha=Q(5,2)
O0=s.Matrix([[Q(3,5),0,0,Q(-4,5)],[0,1,0,0],[0,0,1,0],[Q(4,5),0,0,Q(3,5)]])
rot1=s.eye(4);rot1[:3,:3]=s.Matrix([[1,0,0],[0,Q(3,5),Q(-4,5)],[0,Q(4,5),Q(3,5)]])
rot2=s.eye(4);rot2[:3,:3]=s.Matrix([[Q(5,13),0,Q(12,13)],[0,1,0],[Q(-12,13),0,Q(5,13)]])
O=rot1*rot2*O0
f,c=s.symbols('f c',real=True)
a=alpha*O.T*s.Matrix([[Q(3,10),0,0],[0,Q(2,5),0],[0,0,c],[Q(3,25),Q(1,20),f]])
def L(v):
 x,y,z=v
 return s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def getH(p, a):
 return [p[i]*Id+I*L(a[i,:]) for i in range(4)]
def getK(H):
 return s.kronecker_product(s.eye(2),H[3])+I*sum([s.kronecker_product(pauli[i],H[i]) for i in range(3)],s.zeros(6))
def off(K):
 return s.zeros(6).row_join(K).col_join(K.H.row_join(s.zeros(6)))
def diag(W):
 return W.row_join(s.zeros(6)).col_join(s.zeros(6).row_join(-W))
K=getK(getH(p0,a.subs(c,0)))
A_K=getK(getH(s.zeros(4,1),a.diff(f)))
C_K=getK(getH(s.zeros(4,1),a.diff(c)))
if __name__=='__main__':
 z=K.det(method='domain-ge')
 print(s.factor(z,extension=I))
 print('cleared',s.Poly(z,f).clear_denoms()[1].primitive()[1].as_expr())
 print('factoredQ',s.factor(z))
 print('parms at f:',a)
