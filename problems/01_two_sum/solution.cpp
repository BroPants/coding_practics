#include <vector>
#include <unordered_map>
using namespace std;

vector<int> twoSum(vector<int>& nums, int target) {
    // TODO: implement
    return {};
}

// g++ -std=c++17 -o sol solution.cpp && ./sol
int main() {
    vector<int> n1 = {2,7,11,15}; auto r1 = twoSum(n1, 9);   // [0,1]
    vector<int> n2 = {3,2,4};     auto r2 = twoSum(n2, 6);   // [1,2]
    vector<int> n3 = {3,3};       auto r3 = twoSum(n3, 6);   // [0,1]
    return 0;
}
