#include <vector>
using namespace std;

bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
    // TODO: implement (topological sort / cycle detection)
    return false;
}

int main() {
    vector<vector<int>> p1 = {{1,0}};         // true
    vector<vector<int>> p2 = {{1,0},{0,1}};   // false
    canFinish(2, p1); canFinish(2, p2);
    return 0;
}
