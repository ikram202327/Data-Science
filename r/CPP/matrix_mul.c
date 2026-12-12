#include<stdio.h>
int main(){
    int m,n,p,q,MATRIX1[10][10],MATRIX2[10][10],RESULT[10][10];
    printf("Enter the number of rows of MATRIX-1 :");
    scanf("%d",&m);
    printf("Enter the number of columns of MATRIX-1 :");
    scanf("%d",&n);
    printf("Enter the elements of MATRIX-1 :");
    for(int i = 1 ; i <= m ; i++){
        for(int j = 1 ; j <= n ; j++){
            scanf("%d",&MATRIX1[i][j]);
        }
    }
    printf("\n");
    printf("Enter the number of rows of MATRIX-2 :");
    scanf("%d",&p);
    printf("Enter the number of columns of MATRIX-2 :");
    scanf("%d",&q);
    printf("Enter the elements of MATRIX-2 :");
    for(int i = 1 ; i <= p ; i++){   
        for(int j = 1 ; j <= q ; j++){
            scanf("%d",&MATRIX2[i][j]);
        }
    }
    printf("\n");
    if(n != p){
        printf("Matrix multiplication is not possible");
    }
    else{
        for(int i = 1 ; i <= m ; i++){
            for(int j = 1 ; j <= q ; j++){
                RESULT[i][j] = 0;
                for(int k = 1 ; k <= n ; k++){
                    RESULT[i][j] += MATRIX1[i][k] * MATRIX2[k][j];
                }
            }
        }
        printf("The result of matrix multiplication is :\n");
        for(int i = 1 ; i <= m ; i++){
            for(int j = 1 ; j <= q ; j++){
                printf("%d ",RESULT[i][j]);
            }
            printf("\n");
        }
    }
    return 0;
}