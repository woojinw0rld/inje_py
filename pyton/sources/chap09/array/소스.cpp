#include <stdio.h>
int main()
{
	int a[10];
	for (int i = 0; i < 10; i++)
		a[i] = i;
	printf("a[9]=%d, a[10]=%d, a[11]=%d\n",
			a[9], a[10], a[11]);

	return 0;
}