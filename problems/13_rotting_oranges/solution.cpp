#include <vector>
#include <queue>
using namespace std;

int orangesRotting(vector<vector<int>>& grid) {
    // TODO: implement (multi-source BFS)
    return -1;
}

int main() {
    vector<vector<int>> g1 = {{2,1,1},{1,1,0},{0,1,1}}; // 4
    vector<vector<int>> g2 = {{0,2}};                    // 0
    orangesRotting(g1); orangesRotting(g2);
    return 0;
}
