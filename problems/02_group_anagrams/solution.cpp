#include <vector>
#include <string>
#include <unordered_map>
#include <algorithm>
using namespace std;

vector<vector<string>> groupAnagrams(vector<string>& strs) {
    // TODO: implement
    return {};
}

int main() {
    vector<string> s1 = {"eat","tea","tan","ate","nat","bat"};
    auto r1 = groupAnagrams(s1);  // [["eat","tea","ate"],["tan","nat"],["bat"]]
    return 0;
}
