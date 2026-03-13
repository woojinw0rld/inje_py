#include <stdio.h>
#include <math.h>
#include <float.h>
using namespace std;
// 林籍贸府: ctrl+k+c, 林籍秦力: ctrl+k+u
int main(void) {
	
	double n = 0;
	
	//while (true) {
	//	n += 0.1;
	//	printf("%.20f\n", n);
	//	if (n == 0.3) {
	//		break;
	//	}		
	//}
	
	printf("0.3 ---> %.20f\n", 0.3);
	while (true) {
		n += 0.1;
		printf("%.20f\n", n);
		if (fabs(n - 0.3) <= DBL_EPSILON) {
			break;
		}		
	}

	
	/*double n2 = 0;

	for (int i = 0; i < 3; i++) {
		n2 += 0.1;
	}

	printf("%.20lf", n2);*/

	return 0;
}