#include <vector>
using namespace std;

void moveZeroes(vector<int>& nums) {
    // modifies nums in-place
    // TODO: implement
}

int main() {
    vector<int> n1 = {0,1,0,3,12}; moveZeroes(n1); // [1,3,12,0,0]
    vector<int> n2 = {0};           moveZeroes(n2); // [0]
    vector<int> n3 = {1,0,0,2};    moveZeroes(n3); // [1,2,0,0]
    return 0;
}
