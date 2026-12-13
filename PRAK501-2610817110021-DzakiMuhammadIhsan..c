#include <stdio.h>

int Maxbilangan(int a, int b, int c, int d){
    int max = a;
    if (b > max) {
        max = b;
    }
    if (c > max) {
        max = c;
    }
    if (d > max) {
        max = d;
    }
    return max;
}

int main() {
    int a, b, c, d;
    scanf("%d %d %d %d", &a, &b, &c, &d);
    int hasil = Maxbilangan(a, b, c, d);
    printf("%d\n", hasil);
    return 0;
}