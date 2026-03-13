
#include <stdio.h>
void main()
{
	int ia[2][3] = { 1,2,3,4,5,6 };
	int i, j;
	for (i = 0; i < 2; i++)
		for (j = 0; j < 3; j++)
			printf("Address of ia[%-d][%-d]] = 0x%X, value = %d\n",
				i, j, &ia[i][j], ia[i][j]);
	printf("ia[0]  =0x%X, *ia[0]    =%d\n", ia[0], *ia[0]);
	printf("ia[0]+1=0x%X, *(ia[0]+1)=%d\n", ia[0] + 1, *(ia[0] + 1));
	printf("ia[1]  =0x%X, *ia[1]    =%d\n", ia[1], *ia[1]);
	printf("ia[1]+1=0x%X, *(ia[1]+1)=%d\n", ia[1] + 1, *(ia[1] + 1));

	printf("ia+0=0x%X, *ia    =0x%X, **ia    =%d\n", ia + 0, *ia, **ia);
	printf("ia+1=0x%X, *(ia+1)=0x%X, **(ia+1)=%d\n", ia + 1, *(ia + 1), **(ia + 1));
}

// ctrl+k+c,  ctrl+k+u
// 
//#include <stdio.h>
//void main()
//{
//	int ia[10] = { 0,1,2,3,4,5 };
//	int* ip;
//	//ip = &ia;
//
//	//Correct Ways to Assign
//	ip = ia;  // OR
//	ip = &ia[0];
//	printf("ip=0x%X, *ip=%d\n", ip, *ip);
//}