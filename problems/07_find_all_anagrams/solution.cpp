#include <vector>
#include <string>
#include <unordered_map>
using namespace std;

vector<int> findAnagrams(string s, string p) {
    // TODO: implement
    return {};
}

int main() {
    findAnagrams("cbaebabacd", "abc"); // [0,6]
    findAnagrams("abab", "ab");        // [0,1,2]
    findAnagrams("aa", "bb");          // []
    return 0;
}
