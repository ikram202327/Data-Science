#include<iostream>
using namespace std;
class Node{
    public:
    int val;
    Node* next;
    Node(int val){
    this->val = val;
    }
};
int main(){
Node A(1);
Node B(2);
Node c(5);
Node d(7);
Node e(8);
Node f(3);
Node g(4);
Node h(6);
Node TEMP(0);
A.next = &B;
B.next = &c;
c.next = &d;
d.next = &e;
e.next = NULL;
Node* head1 = &A;
Node* head2 = &B;
Node* temp = &TEMP;
Node* a = &A;
Node* b = &B;
Node* c = &TEMP;
int n = 1;
while(a->next != NULL){
a = a->next;
n++;
}
a = head1;
int n2 = 1;
while(b->next != NULL){
    b = b->next;
    n2++;
}
b = head2;

for(int i = 1; i <= n; i++){
    for(int j = 1; j <= n2; j++){
        if(a = NULL){
            c->next = b;
            break;
        }
        if(b == NULL){
            c->next = a;
            break;
        }
        if(a->val < b->val){
            c->next = a;
            a = a->next;
            b = b->next;
        }
        else{
            c->next  = b;
            a = a->next;
            b = b->next;
        }
    }
    cout<<c->next;
}

}
//Answer to be corrected.