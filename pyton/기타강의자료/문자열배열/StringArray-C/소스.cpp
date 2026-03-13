#include <stdio.h>
int main()
{
	//int 5abc = 4;
	char colors[6][10] = { "red", "purple", "blue", "green", "yellow", "orange" };
	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %s \n", i, colors[i]);
	}

	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %s \n", i, *(colors+i));
	}
	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %c \n", i, **(colors + i));
	}

	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %c \n", i, *(*(colors + i)+0) );
	}

}
//int main()
//{
//	int a[6] = {1,2,3,4,5,6};
//
//	for (int i = 0; i < 6; i++)
//	{
//		printf("a[%d] : %d \n", i, a[i]);
//	}
//
//	for (int i = 0; i < 6; i++)
//	{
//		printf("a[%d] : %d \n", i, *(a+i));
//	}
//}