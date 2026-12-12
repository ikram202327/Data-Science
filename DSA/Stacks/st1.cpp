#include<iostream>
using namespace std;
void print(stack<int>& st){
    stack<int>helper;
    while(st.size() > 0){
        helper.push(st.top());
        cout<<st.top()<<" ";
        st.pop();
    }
    while(helper.size() > 0){
        st.push(helper.top());
        helper.pop();
    }
}

void print_reverse(stack<int>& st){
    stack<int>helper;
    while(st.size() > 0){
        helper.push(st.top());
        st.pop();
    }
    while(helper.size() > 0){
        st.push(helper.top());
        cout<<helper.top()<<" ";
        helper.pop();
    }
}

int main(){
    stack<int>st;
    st.push(10);
    st.push(20);
    st.push(30);
    st.push(40);
    st.push(50);
    st.push(60);
    st.push(70);
    print(st);
    return 0;
}