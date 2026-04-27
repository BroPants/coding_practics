#include <stack>
using namespace std;

class MyQueue {
public:
    MyQueue() {
        // TODO: implement
    }

    void push(int x) {
        // TODO: implement
    }

    int pop() {
        // TODO: implement
        return -1;
    }

    int peek() {
        // TODO: implement
        return -1;
    }

    bool empty() {
        // TODO: implement
        return true;
    }
};

int main() {
    MyQueue q;
    q.push(1); q.push(2);
    q.peek();  // 1
    q.pop();   // 1
    q.empty(); // false
    return 0;
}
