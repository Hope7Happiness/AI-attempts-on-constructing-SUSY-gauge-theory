import XuGap.ActualGroundWordCompression
import XuGap.ActualCompactAdjointRow
import XuGap.ActualContinuumSmearShift
noncomputable section
open MeasureTheory Set
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

/-- A literal compact smear of an original homogeneous physical label.
Gauge invariance belongs to the original common physical field roster,
not to a new operator on the ambient Hilbert space. -/
structure ActualGroundAtom (F:ContinuumFields S.resolution ι) where
  i:ι
  f:SpaceTest
  compact:HasCompactSupport (⇑f:Momentum→ℂ)

variable {F}
def ActualGroundAtom.field (A:ActualGroundAtom F):F.fields univ:=
  ⟨F.smear A.i A.f,A.i,A.f,A.compact,subset_univ _,rfl⟩

def ActualGroundAtom.par (A:ActualGroundAtom F):Bool:=F.parity A.i

def ActualGroundAtom.shift (A:ActualGroundAtom F) (y:Momentum):ActualGroundAtom F where
  i:=A.i
  f:=actualTestShift y A.f
  compact:=actualTestShift_compact A.f A.compact y

def ActualGroundAtom.back (A:ActualGroundAtom F):ActualGroundAtom F where
  i:=F.conjugate A.i
  f:=actualCompConjugated A.f
  compact:=by
    unfold HasCompactSupport
    rw [actualConjugated_support]
    exact A.compact

theorem ActualGroundAtom.backAct (A:ActualGroundAtom F):
    A.back.field.val.act=A.field.val.back:=(actualCompactSmear_back F A.i A.f A.compact).symm

theorem ActualGroundAtom.backPar (A:ActualGroundAtom F):A.back.par=A.par:=F.same A.i

def actualGroundWordParity : List (ActualGroundAtom F)→Bool
  | []=>false
  | A::l=>xor A.par (actualGroundWordParity l)

def actualGroundAtomAct (l:List (ActualGroundAtom F)):Module.End ℂ S.resolution.smooth:=
  actualSectorsWordAct F (l.map ActualGroundAtom.field)

def actualGroundAtomBack (l:List (ActualGroundAtom F)):Module.End ℂ S.resolution.smooth:=
  actualSectorsWordBack F (l.map ActualGroundAtom.field)

def actualGroundAtomCorner (l:List (ActualGroundAtom F)):H→L[ℂ]H:=
  actualGroundWordCorner F (l.map ActualGroundAtom.field)

@[simp] theorem actualGroundAtomAct_nil:actualGroundAtomAct (F:=F) []=1:=rfl
@[simp] theorem actualGroundAtomAct_cons (A:ActualGroundAtom F) (l:List (ActualGroundAtom F)):
    actualGroundAtomAct (A::l)=A.field.val.act*actualGroundAtomAct l:=rfl

theorem actualGroundAtomAct_append (l q:List (ActualGroundAtom F)):
    actualGroundAtomAct (l++q)=actualGroundAtomAct l*actualGroundAtomAct q:=by
  induction l with
  | nil=>simp
  | cons A l ih=>simp [ih,mul_assoc]

theorem actualGroundAtomBack_reverse (l:List (ActualGroundAtom F)):
    actualGroundAtomAct (l.reverse.map ActualGroundAtom.back)=actualGroundAtomBack l:=by
  induction l with
  | nil=>rfl
  | cons A l ih=>
    rw [List.reverse_cons,List.map_append,actualGroundAtomAct_append,ih]
    simp only [List.map_singleton,actualGroundAtomAct_cons,actualGroundAtomAct_nil,mul_one,
      ActualGroundAtom.backAct]
    rfl

theorem actualGroundWordParity_append (l q:List (ActualGroundAtom F)):
    actualGroundWordParity (l++q)=xor (actualGroundWordParity l) (actualGroundWordParity q):=by
  induction l with
  | nil=>simp [actualGroundWordParity]
  | cons A l ih=>simp only [List.cons_append,actualGroundWordParity,ih]; rw [Bool.xor_assoc]

theorem actualGroundWordParity_back (l:List (ActualGroundAtom F)):
    actualGroundWordParity (l.reverse.map ActualGroundAtom.back)=actualGroundWordParity l:=by
  induction l with
  | nil=>rfl
  | cons A l ih=>
    rw [List.reverse_cons,List.map_append,actualGroundWordParity_append,ih]
    simp [actualGroundWordParity,ActualGroundAtom.backPar,Bool.xor_comm]

#print axioms XuGap.ActualGroundAtom.backAct
#print axioms XuGap.ActualGroundAtom.backPar
#print axioms XuGap.actualGroundAtomAct_nil
#print axioms XuGap.actualGroundAtomAct_cons
#print axioms XuGap.actualGroundAtomAct_append
#print axioms XuGap.actualGroundAtomBack_reverse
#print axioms XuGap.actualGroundWordParity_append
#print axioms XuGap.actualGroundWordParity_back
end XuGap
