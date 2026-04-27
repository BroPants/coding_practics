#include <string>
#include <stack>
using namespace std;

bool isValid(string s) {
    // TODO: implement
    return false;
}

int main() {
    isValid("()");      // true
    isValid("()[]{}");  // true
    isValid("(]");      // false
    isValid("{[]}");    // true
    return 0;
}
