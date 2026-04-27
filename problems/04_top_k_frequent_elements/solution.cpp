#include <vector>
#include <unordered_map>
#include <queue>
using namespace std;

vector<int> topKFrequent(vector<int>& nums, int k) {
    // TODO: implement
    return {};
}

int main() {
    vector<int> n1 = {1,1,1,2,2,3}; auto r1 = topKFrequent(n1, 2); // [1,2]
    vector<int> n2 = {1};            auto r2 = topKFrequent(n2, 1); // [1]
    return 0;
}
