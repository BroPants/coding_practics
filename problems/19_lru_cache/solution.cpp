#include <unordered_map>
#include <list>
using namespace std;

class LRUCache {
public:
    LRUCache(int capacity) {
        // TODO: implement
    }

    int get(int key) {
        // return value if exists, else -1
        // TODO: implement
        return -1;
    }

    void put(int key, int value) {
        // insert/update; evict LRU when over capacity
        // TODO: implement
    }
};

int main() {
    LRUCache c(2);
    c.put(1,1); c.put(2,2);
    c.get(1);   // 1
    c.put(3,3);
    c.get(2);   // -1
    c.put(4,4);
    c.get(1);   // -1
    c.get(3);   // 3
    c.get(4);   // 4
    return 0;
}
