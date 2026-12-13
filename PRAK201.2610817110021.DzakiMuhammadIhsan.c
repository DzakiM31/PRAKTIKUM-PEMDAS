#include <stdio.h>

int main() {
    char nama[77], nim[77], kelas[77];
    char ttl[77], alamat[77], hobby[77], no_hp[77];

    printf("Nama                  : ");
    fgets(nama, sizeof(nama), stdin);

    printf("NIM                   : ");
    fgets(nim, sizeof(nim), stdin);

    printf("Kelas Paralel         : ");
    fgets(kelas, sizeof(kelas), stdin);

    printf("Tempat/Tanggal Lahir  : ");
    fgets(ttl, sizeof(ttl), stdin);

    printf("Alamat                : ");
    fgets(alamat, sizeof(alamat), stdin);

    printf("Hobby                 : ");
    fgets(hobby, sizeof(hobby), stdin);

    printf("No. HP                : ");
    fgets(no_hp, sizeof(no_hp), stdin);

    printf("\nNama                  : %s", nama);
    printf("NIM                   : %s", nim);
    printf("Kelas Paralel         : %s", kelas);
    printf("Tempat/Tanggal Lahir  : %s", ttl);
    printf("Alamat                : %s", alamat);
    printf("Hobby                 : %s", hobby);
    printf("No. HP                : %s", no_hp);

    return 0;
}