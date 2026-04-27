#include <vector>
#include <stack>
using namespace std;

vector<int> dailyTemperatures(vector<int>& temperatures) {
    // TODO: implement (monotonic stack)
    return {};
}

int main() {
    vector<int> t1 = {73,74,75,71,69,72,76,73}; // [1,1,4,2,1,1,0,0]
    vector<int> t2 = {30,40,50,60};              // [1,1,1,0]
    dailyTemperatures(t1); dailyTemperatures(t2);
    return 0;
}
