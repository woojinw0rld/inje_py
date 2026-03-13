#include <windows.h>
#include <stdio.h>
#include <time.h>

LARGE_INTEGER st1, ed1, st2, ed2, freq;
double exeTime;

UINT Sum(UINT uNum) {

	// Call Sum recursively.
	return((uNum == 0) ? 0 : (uNum + Sum(uNum - 1)));
}

int main()
{
	TCHAR str[100];
	__int64 sum = 0;
	st1.QuadPart = 0; ed1.QuadPart = 0; st2.QuadPart = 0; ed2.QuadPart = 0;
	
	QueryPerformanceCounter(&st1);
	for (int i = 1; i <= 90000; i++) sum += i;
	QueryPerformanceCounter(&ed1);

	printf("sum=%I64u\n", sum);

	QueryPerformanceFrequency(&freq); 
	exeTime = ((double)(ed1.QuadPart - st1.QuadPart)) / ((double)freq.QuadPart);
	printf("단순 summation 실행시간 : %.8lf\n", exeTime);
	//stack 늘리기 : 링커-시스템-스택예약크기 100 000000 (100M) default: 1M bytes
	sum = 0;
	QueryPerformanceCounter(&st2);
	sum = Sum(90000);
	QueryPerformanceCounter(&ed2);

	printf("sum=%I64u\n", sum);

	//QueryPerformanceFrequency(&freq);
	exeTime = ((double)(ed2.QuadPart - st2.QuadPart)) / ((double)freq.QuadPart);
	printf("재귀 summation 실행시간 : %.8lf\n", exeTime);
	return 0;
}