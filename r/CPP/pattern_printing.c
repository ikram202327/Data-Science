#include<stdio.h>
int main(){
    int i,j,k;
    for(i=1;i<=50;i++){
        for(k = 1 ; k <= 50 - i ; k++){
            printf(" ");
        }
        for(j=1;j<=2*i - 1;j+=1){
            printf("*");
        }
        printf("\n");
    }
    return 0;
}