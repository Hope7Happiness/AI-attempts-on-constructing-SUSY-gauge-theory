// Enclose the staggered spatial pulse on the five-angle midpoint grid.
// Issue #305. Li Botao, operator. OpenAI Codex GPT-6.
// Run with check_overlap_site_hessian_dec19.py, strict binary64 arithmetic.
#include <array>
#include <cassert>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>

#if defined(__FAST_MATH__) || defined(NDEBUG)
#error Strict arithmetic and live assertions are required
#endif
static_assert(FLT_EVAL_METHOD == 0);
static_assert(std::numeric_limits<double>::is_iec559 && DBL_MANT_DIG == 53);
constexpr double eps = 0x1p-49;
constexpr double tiny = 0x1p-900;
struct Ball {
    double x, r;
    Ball(int n=0) : x(n), r(0) {}
    Ball(double center, double radius) : x(center), r(radius) {}
};
Ball pad(double z, double R) {
    return {z, (R + eps*std::abs(z) + tiny)*(1+eps)};
}
Ball operator+(Ball x, Ball y) {
    return pad(x.x+y.x, x.r+y.r);
}
Ball operator-(Ball x, Ball y) {
    return pad(x.x-y.x, x.r+y.r);
}
Ball operator*(Ball x, Ball y) {
    return pad(x.x*y.x, (std::abs(x.x)+x.r)*y.r+std::abs(y.x)*x.r);
}
Ball inverse(Ball y) {
    assert(y.x-y.r > 0x1p-24 && y.x < 1024);
    double z = 1/y.x;
    return pad(z, z*y.r/(y.x-y.r));
}
Ball root(Ball y) {
    assert(y.x-y.r > 0.5 && y.x < 64);
    double z = std::sqrt(y.x);
    return pad(z, y.r/z);
}
constexpr int n = 160;
constexpr int m = n/2;
using Line = std::array<Ball, m>;
struct Frequency {
    Ball k, w, iw, scaled, spin, along, leg;
};
// First direction has momentum shift pi. The remaining spatial
// directions are symmetric under interchange and each sign reversal.
int main() {
    assert(std::fegetround()==FE_TONEAREST);
    Line cosine, sine, twiceCos, twiceSin;
    for(int i=0; i<m; ++i) {
        long long ci, si;
        if(!(std::cin >> ci >> si)) return 2;
        assert(std::abs(ci) <= (1LL<<50) && std::abs(si) <= (1LL<<50));
        cosine[i] = Ball(ci*0x1p-50, 0x1p-50);
        sine[i] = Ball(si*0x1p-50, 0x1p-50);
        twiceCos[i] = 2*cosine[i]*cosine[i]-1;
        twiceSin[i] = 2*cosine[i]*sine[i];
    }
    Ball total;
    long long count = 0;
    for(int i=0; i<m/2; ++i) {
        const Ball a=cosine[i], t=1-a*a, e=2*a*a-1;
        Ball subtotal;
        for(int j=0;j<m;++j) for(int k=j;k<m;++k) {
            const Ball b=cosine[j], c=cosine[k], trans=2-b*b-c*c;
            std::array<Frequency, m> p,q;
            for(int h=0; h<m; ++h) for(int s : {-1,1}) {
                const Ball d=cosine[h];
                auto& v = (s<0?p:q)[h];
                v.k=3+s*a-b-c-d;
                v.w=root(v.k*v.k+t+trans+1-d*d);
                v.iw=inverse(v.w);
                v.scaled=v.k*v.iw;
                v.spin=inverse(2*(1+v.scaled));
                v.along=v.k*a+s*t;
                v.leg=(2*a*v.along-v.k)*v.iw;
            }
            Ball plane;
            for(int l=0; l<m; ++l) {
                const auto& left = p[l];
                Ball row;
                for(int h=0; h<m; ++h) {
                    const auto& right = q[h];
                    const Ball iv=left.iw*right.iw;
                    const Ball main=(2*left.along*right.along
                                  -(left.k*right.k-t+trans))*iv;
                    const Ball odd=sine[l]*sine[h]*iv;
                    const Ball den=inverse(left.w+right.w);
                    const Ball cosinePart=twiceCos[l]*twiceCos[h];
                    const Ball sinePart=twiceSin[l]*twiceSin[h];
                    for(int sign : {-1,1}) {
                        const Ball x=main-sign*odd;
                        const Ball A=(right.leg+x)*left.spin;
                        const Ball B=(left.leg+x)*right.spin;
                        const Ball C=(e+right.leg+left.leg+x)*left.spin*right.spin;
                        const Ball F=(-4*(2*(1-x)*C+(2*A-1)*B-A+Ball(0.5,0))*den
                                     -2*((2*A-x)*left.iw+(2*B-x)*right.iw))*den;
                        row = row + (cosinePart+sign*sinePart)*F;
                    }
                }
                plane=plane+row;
            }
            // Sign reversal of the two times together, three spatial
            // reversals, x -> x+pi with u <-> v, and y <-> z.
            int mult = j==k ? 32 : 64;
            subtotal=subtotal+mult*plane;
            count+=2LL*m*m*mult;
        }
        total=total+subtotal;
    }
    assert(count==1LL*n*n*n*n*n);
    assert(std::abs(total.x)<1e15 && total.r<1e6);
    // The thresholds are compared before division by the exact grid count.
    const double a=total.x-total.r, b=total.x+total.r;
    std::cout << std::setprecision(17) << "count " << count << " sum "
              << total.x << " error " << total.r << std::endl;
    assert(a > -0.0005999*count && b < -0.0005801*count);
}
