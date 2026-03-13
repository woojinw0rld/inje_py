#include<stdio.h>
int main()
{
	int a = 3, b = -3;
	//float f = -1.5;
	float f = 0.4;      //0x 3e cc cc cd 
	//double f = 0.4;
	printf("%.20lf\n",f);  //0xbf c0 00 00
	return 0;
}