#include <stdio.h>
#include <conio.h>
int main()
{
	char colors[6][10] = { "red", "purple", "blue", "green", "yellow", "orange" };
	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %s \n", i, colors[i]);
	}

	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %s \n", i, *(colors+i));
	}

	// 실습과제 1
	// printf("%c", colors[i][j]); 로 바로 위와 동일하게 문자열 출력 

	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %c \n", i, **(colors + i));
	}

	for (int i = 0; i < 6; i++)
	{
		printf(" colors[%d] : %c \n", i, *(*(colors + i)+0) );
	}
	
	// 실습과제 2
	// 바로 위의 방식으로 문자열 뒤에서부터 출력하기(뒤집어 출력하기)
	_getch();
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