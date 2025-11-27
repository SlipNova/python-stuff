
#include <iostream>
#include <algorithm>
#include <vector>
#include <string>
#include <stack>
#include <queue>
#include <deque>
#include <map>
#include <set>
#include <unordered_set>
#include <unordered_map>
#include <cmath>
#include <climits>
#include <numeric>
#include <iomanip>
#include <stdexcept>

typedef long long ll;
typedef long double ld;

const int MOD = 1e9 + 7;

using namespace std;

class edge {
public:
    int from;
    int to;
    ld cost;
    
    edge(int _from, int _to) {
        from = _from;
        to = _to;
        cost = 0;
    }
    
    edge(int _from, int _to, ld _cost) {
        from = _from;
        to = _to;
        cost = _cost;
    }

    void readEdge() {
        int _from, _to;
        ld _cost;
        cin >> _from >> _to >> _cost;
        from = _from;
        to = _to;
        cost = _cost;
    }
};

class UndirectedGraph : public edge {
public:
    int Vertices;
    Vector<edge> Edges;
    vector<vector<int>> Adj;

    UndirectedGraph(vector<vector<int>> _Adj, vector<edges> _Edges) {
        Adj = _Adj;
        for (int i = 0; i < _n; i++) {
            Vertices[i] = i;
        }
        Edges = _Edges;
    }
    
    void readGraph() {
        int n, m;
        cin >> n >> m;
        Vertices = n;
        for (int i = 0; i < m; i++) {
            edge e;
            e.readEdge();
            Edges.push_back(e);
            Adj[e.from].push_back(e.to);
        }
    }



};

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    UndirectedGraph G;
    G.readGraph();
    return 0;
}


