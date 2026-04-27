#include <vector>
#include <algorithm>
using namespace std;

vector<vector<int>> merge(vector<vector<int>>& intervals) {
    // TODO: implement
    return {};
}

int main() {
    vector<vector<int>> i1 = {{1,3},{2,6},{8,10},{15,18}}; // [[1,6],[8,10],[15,18]]
    vector<vector<int>> i2 = {{1,4},{4,5}};                // [[1,5]]
    merge(i1); merge(i2);
    return 0;
}
