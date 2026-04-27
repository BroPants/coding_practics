#include <vector>
using namespace std;

int search(vector<int>& nums, int target) {
    // TODO: implement (binary search)
    return -1;
}

int main() {
    vector<int> n1 = {4,5,6,7,0,1,2}; search(n1, 0); // 4
    vector<int> n2 = {4,5,6,7,0,1,2}; search(n2, 3); // -1
    vector<int> n3 = {1};              search(n3, 1); // 0
    return 0;
}
