#include<stdio.h>
#include <inttypes.h>
int main()
{
	//int fact = 1;  
	//uint64_t fact = 1;  // %I64u  별의미는 없다
	int64_t  fact = 1;
	for (int i = 1; i < 30; i++)
	{
		fact *= i;
		printf("%3d! = %I64d \n", i, fact);
	}  //int형은 12! 까지 

	return 0;
}