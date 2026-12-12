// Node ka address Node* data type me store hoga
#include<iostream>
using namespace std;
// class Node{ //USER DEFINED DATA TYPE
// public:
// int val;
// Node* next;
// };
// int main(){
//     Node a;
//     a.val = 7;
//     Node b;
//     b.val = 0;
//     Node c;

// }

                //         OR
                //    BY USING CONSTRUCTORS
class Node{ //USER DEFINED DATA TYPE
public:
int val;
Node* next;
Node(int val){
    this->val = val;
}
};
int main(){
    Node a(7); //Head
    Node b(0);
    Node c(1);
    Node d(8);
    Node e(2);
    // Attaching Nodes
    a.next = &b;
    b.next = &c;
    c.next = &d;
    d.next = &e;
    cout<<(*(a.next)).val<<endl;    //(*a.next) = b ; (*a.next).val = b.val
    cout<<(a.next)->val;
}