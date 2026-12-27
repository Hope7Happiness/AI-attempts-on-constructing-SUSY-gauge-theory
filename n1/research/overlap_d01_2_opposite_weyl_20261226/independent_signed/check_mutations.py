"""Run standalone mutants. Unexpected errors do not qualify as detection."""
import pathlib
import subprocess
import sys
import tempfile

assert __debug__
root=pathlib.Path(__file__).resolve().parent
cases=[
    ('check_opening.py','q[j]-q[j]*quat','q[j]+q[j]*quat','assert vec(g).applyfunc'),
    ('check_opening.py','(-1)**inv*f*g','f*g','assert top(0,5,3,6)'),
    ('check_opening.py','==-D[4,4] and','==D[4,4] and','assert top(0,1,2,3)'),
    ('check_opening.py','one,-r*one','one,r*one','assert low==one/z'),
    ('check_fourier.py','-a],[-a,b]','-a],[a,b]','assert s.expand(J.det()'),
    ('check_ap.py','T@np.diag([1.,1.,s])','T@np.eye(3)','assert np.linalg.norm(obs@D@obs'),
]
with tempfile.TemporaryDirectory() as d:
    for name,old,new,needed in cases:
        source=(root/name).read_text()
        assert source.count(old)==1
        p=pathlib.Path(d)/name
        p.write_text(source.replace(old,new))
        r=subprocess.run([sys.executable,'-I','-B','-W','error',str(p)],
                         capture_output=True,text=True,timeout=90)
        assert r.returncode==1 and 'AssertionError' in r.stderr and needed in r.stderr, r.stderr
        print("caught",name,new,needed)
