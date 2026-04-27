#include <vector>
#include <queue>
using namespace std;

int findKthLargest(vector<int>& nums, int k) {
    // TODO: implement (min-heap or quickselect)
    return 0;
}

int main() {
    vector<int> n1 = {3,2,1,5,6,4}; findKthLargest(n1, 2); // 5
    vector<int> n2 = {3,2,3,1,2,4,5,5,6}; findKthLargest(n2, 4); // 4
    return 0;
}
