
#include <iostream>
#include <algorithm>
#include <vector>
#include <string>
#include <stack>
#include <set>
#include <unordered_set>
#include <queue>
#include <deque>
#include <map>
#include <unordered_map>
#include <numeric>
#include <cmath>
#include <chrono>

using namespace std;
using namespace std::chrono;

void doo(vector <vector <int>> &sub, int k) {
    int n = sub.size();
    for (int i = 0; i < n; i++) {
        if (sub[i].empty()) {
            vector <int> temp;
            temp.push_back(k);
            sub.push_back(temp);
        }
        else {
            vector <int> temp = sub[i];
            temp.push_back(k);
            sub.push_back(temp);
        }
    }
}



void searchs(vector <int> &a, vector <vector <int>> &subsets) {
    int n = a.size();
    for (int i = 0; i < n; i++) {
        doo(subsets, a[i]);
    }
}

// b = 1011 
// i = 0001, 00010, 0100, 1000
// b & i = 1, 1, 0, 1
vector <vector <int>> dooo(vector <int> &num) {
    int n = num.size();
    vector <vector <int>> subs;
    for (int b = 0; b < (1 << n); b++) {
        vector <int> curr;
        for (int i = 0; i < n; i++) {
            if ((1 << i) & b) curr.push_back(num[i]);
        }
        subs.push_back(curr);
    }
    return subs;
}

void calcSubset(vector<int>& A, vector<vector<int> >& res, vector<int>& subset, int index) {
    for (int i = index; i < A.size(); i++) {
        subset.push_back(A[i]);
        calcSubset(A, res, subset, i + 1);
        subset.pop_back();
    }
}

vector<int> subset; // To store current subset
int n; // Size of the set

void search(int k) {
    if (k == n) {
        // Base case: Process or use the generated subset
        cout << "{";
        for (int i = 0; i < subset.size(); ++i) {
            cout << subset[i];
            if (i < subset.size() - 1) {
                cout << ", ";
            }
        }
        cout << "}" << endl;
    } else {
        // Recursive case
        // Option 1: Do not include element k in the current subset
        search(k + 1);

        // Option 2: Include element k in the current subset
        subset.push_back(k);
        search(k + 1);
        subset.pop_back();
    }
}

void generateSubsets(int size) {
    n = size; // Set the size of the set
    search(0); // Start the search from element 0
}

int main() {
    int size;
    cout << "Enter the size of the set: ";
    cin >> size;
    generateSubsets(size);
    return 0;
}
