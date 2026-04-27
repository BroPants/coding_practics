#include <vector>
#include <algorithm>
using namespace std;

vector<vector<int>> threeSum(vector<int>& nums) {
    // TODO: implement
    return {};
}

int main() {
    vector<int> n1 = {-1,0,1,2,-1,-4}; // [[-1,-1,2],[-1,0,1]]
    vector<int> n2 = {0,1,1};           // []
    vector<int> n3 = {0,0,0};           // [[0,0,0]]
    threeSum(n1); threeSum(n2); threeSum(n3);
    return 0;
}
