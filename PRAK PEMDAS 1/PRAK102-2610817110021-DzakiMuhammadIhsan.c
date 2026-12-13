#include <stdio.h>

int main() {
    int a = 4, b = 8, c = 3;
    float hasil = (float)(a * b) / c;

    printf("variable a = %d\n", a);
    printf("variable b = %d\n", b);
    printf("variable c = %d\n", c);
    printf("hasil dari a dikali b dibagi c = %.2f\n", hasil);
    return 0;
}