#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int func(int low, int high, int table[], int N, int results[], int counter) {
    for (int i = 0; i < N; i++)
        if (table[i] >= low && table[i] <= high)
            results[counter++] = table[i];

    return counter;
}

int main() {
    long N, counter = 0;
    long low, high;
    double time_taken;

    printf("Enter array size\n");
    printf("N: ");
    scanf("%ld", &N);

    int *table = malloc(sizeof(int) * N);
    int *table2 = malloc(sizeof(int) * N);

    printf("Enter search range bounds for low and high\n");
    printf("low: ");
    scanf("%ld", &low);
    printf("high: ");
    scanf("%ld", &high);

    srand(time(NULL));

    for (int i = 0; i < N; i++)
        table[i] = rand() % N;

    clock_t start = clock();
    counter = func(low, high, table, N, table2, counter);
    clock_t end = clock();

    time_taken = (double)(end - start) / CLOCKS_PER_SEC;

    printf("\nThe elements within the range are:\n");
    for (int i = 0; i < counter; i++)
        printf("%d\n", table2[i]);

    printf("Found %ld elements within range [%ld, %ld]\n", counter, low, high);
    printf("Execution time: %.20f seconds\n", time_taken);

    free(table);
    free(table2);

    return 0;
}
