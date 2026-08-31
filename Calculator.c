#include <stdio.h>

int add(int a, int b);
int subtract(int a, int b);
int multiply(int a, int b);
int divide(int a, int b);
int remander(int a, int b);
int abs(int a);
int power(int a, int b);

int main(){
    int selection;
    int num1;
    int num2;
    while(1==1){
    printf("Select an operation:\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Integer Division\n");
    printf("5. Remainder Division\n6. Exponentiation\n");
    scanf("%d", &selection);
    printf("Enter the first number: ");
    scanf("%d", &num1);
    if(selection == 1){
        printf("Enter the second number: ");
        scanf("%d", &num2);
        printf("Output: %d", add(num1, num2));
    }
    if(selection == 2){
        printf("Enter the number to be subtracted: ");
        scanf("%d", &num2);
        printf("Output: %d", subtract(num1, num2));
    } 
    if(selection == 3){
        printf("Enter the second number: ");
        scanf("%d", &num2);
        printf("Output: %d", multiply(num1, num2));
    } 
    if(selection == 4 || selection == 5){
        printf("Enter the divisor: ");
        scanf("%d", &num2);
        printf("Output: %d", divide(num1, num2));
        if(selection == 5){
            printf(" remainder %d", remander(num1, num2));
        }
    }
    if(selection == 6){
        printf("Enter the power you want to raise it to: ");
        scanf("%d", &num2);
        if(num2 >= 0){
            printf("Output: %d", power(num1, num2));
        }
        else{
            printf("Output: 1/%d", power(num1, num2));
        }
    }
    printf("\n\n");
    }
    return 0;
}

int add(int a, int b){
    for(int i = 0; i < b; i++){
        a++;
    }
    return a;
}

int subtract(int a, int b){
    for(int i = 0; i < b; i++){
        a--;
    }
    return a;
}

int multiply(int a, int b){
    int p = 0;
    for(int i = 0; i < b; i++){
        p = add(p, a);
    }
    return p;
}

int divide(int a, int b){
    int q = 0;
    int n = a;
    while(subtract(a, b) >= 0){
        q++;
        a = subtract(a, b);
    }
    return q;
}

int remander(int a, int b){
    return subtract(a, multiply(b, divide(a, b)));
}

int abs(int a){
    if(a < 0){
        return 0 - a;
    }
    return a;
}

int power(int a, int b){
    int p = 1;
    
    for(int i = 0; i < abs(b); i++){
        p = multiply(p, a);
    }
    return p;
}