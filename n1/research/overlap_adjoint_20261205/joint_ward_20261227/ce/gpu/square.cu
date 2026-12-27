// Exact product on every ambient pair of row and column indices.
// Read validated matrices on stdin from square.py. No floating point.
#include <cuda_runtime.h>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using namespace std;
using ll = long long;
static_assert(sizeof(ll) == 8 && sizeof(int) == 4);

void require(bool ok, const char* msg) {
    if (!ok) { cerr << msg << '\n'; exit(1); }
}
void check(cudaError_t err) { require(err == cudaSuccess, cudaGetErrorString(err)); }

template<class T>
T* copy_device(const vector<T>& src) {
    T* ptr = nullptr;
    check(cudaMalloc(&ptr, sizeof(T) * src.size()));
    check(cudaMemcpy(ptr, src.data(), sizeof(T)*src.size(), cudaMemcpyHostToDevice));
    return ptr;
}

struct Entry { int col, val; };
struct Stats { int seen, nonzero, changed, wrong; };

__global__ void product(int u, int t, const int* x, const Entry* y, const int* start,
                        const int* hit, Stats* out) {
    const int row = blockIdx.y, col = blockIdx.x * blockDim.x + threadIdx.x;
    if (row >= t || col >= u) return;
    ll sum = 0, altered = 0, expected = 0;
    for (int k = start[row]; k < start[row + 1]; ++k) {
        const Entry e = y[k];
        const ll a = x[e.col*u + col];
        sum += a * ll(e.val);
        altered += a * (ll(e.val) + (k == hit[row]));
        if (k == hit[row]) expected = a;
    }
    atomicAdd(&out[row].seen, 1);
    if (sum) atomicAdd(&out[row].nonzero, 1);
    if (altered) atomicAdd(&out[row].changed, 1);
    if (altered != expected) atomicAdd(&out[row].wrong, 1);
}

int number() {
    int v;
    require(bool(cin >> v), "bad integer");
    return v;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cudaDeviceProp info{};
    check(cudaGetDeviceProperties(&info, 0));
    cerr << info.name << " CC " << info.major << "." << info.minor << '\n';
    string label;
    while (cin >> label) {
        const int u = number(), v = number(), t = number();
        require(0 < u && u <= 3000 && 0 < v && v <= 12000 &&
                0 < t && t <= 36000, "invalid block");
        vector<int> x(u*v), deg(v), start(t+1), hit(t,-1);
        vector<Entry> y;
        ll xmax = 0, ymax = 0, width = 0, paths = 0;
        for (int i = 0; i < v; ++i) {
            deg[i] = number();
            require(0 <= deg[i] && deg[i] <= u, "bad X degree");
            int last = -1;
            for (int k = 0; k < deg[i]; ++k) {
                const int j = number(), a = number();
                require(last < j && j < u && a != 0, "bad X");
                x[i*u + j] = a;
                last = j;
                xmax = max(xmax, abs(ll(a)));
            }
        }
        for (int i = 0; i < t; ++i) {
            const int n = number();
            require(0 <= n && n <= v, "bad Y degree");
            width = max(width, ll(n));
            int last = -1;
            for (int k = 0; k < n; ++k) {
                const int j = number(), b = number();
                require(last < j && j < v && b != 0, "bad Y");
                if (hit[i] < 0 && deg[j]) hit[i] = int(y.size());
                y.push_back({j,b});
                paths += deg[j];
                last = j;
                ymax = max(ymax, abs(ll(b)));
            }
            start[i+1] = int(y.size());
        }
        require(xmax && ymax && width && xmax <= numeric_limits<ll>::max() /
                (ymax+1) / width, "signed accumulation bound exceeded");
        vector<Stats> stats(t);
        auto dx = copy_device(x);
        auto dy = copy_device(y);
        auto ds = copy_device(start);
        auto dh = copy_device(hit);
        auto dr = copy_device(stats);
        product<<<dim3((u+127)/128, t), 128>>>(u,t,dx,dy,ds,dh,dr);
        check(cudaGetLastError());
        check(cudaMemcpy(stats.data(), dr, t*sizeof(Stats), cudaMemcpyDeviceToHost));
        int controls = 0;
        for (int i = 0; i < t; ++i) {
            Stats s = stats[i];
            require(s.seen == u && !s.nonzero && !s.wrong, "bad product or coverage");
            require(s.changed == (hit[i] < 0 ? 0 : deg[y[hit[i]].col]), "missed control");
            controls += hit[i] >= 0;
        }
        cout << label << " " << ll(u)*t << " " << paths << " " << controls << endl;
        check(cudaFree(dr)); check(cudaFree(dh)); check(cudaFree(ds));
        check(cudaFree(dy)); check(cudaFree(dx));
    }
    return 0;
}
