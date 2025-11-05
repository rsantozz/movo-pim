#include <stdio.h>

int main() {
    float np1, np2, pim, media;

    // Lê as notas enviadas pelo Python
    scanf("%f %f %f", &np1, &np2, &pim);

    media = (4 * np1 + 4 * np2 + 2 * pim) / 10.0;

    if (media >= 7)
        printf("Aprovado\n");
    else if (media >= 5)
        printf("Recuperacao\n");
    else
        printf("Reprovado\n");

    return 0;
}
