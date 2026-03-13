#include <stdio.h>
#include <string.h>
int main()
{
	char plain_text[128] = "Love will find a way.";
	char encrypted_text[128] = { '0' };
	char decrypted_text[128] = { '0' };

	for (int i = 0; i < strlen(plain_text); i++)
		encrypted_text[i] = plain_text[i] + 1;
	printf("encrypted_text : %s\n", encrypted_text);

	for (int i = 0; i < strlen(plain_text); i++)
		decrypted_text[i] = encrypted_text[i] - 1;
	printf("decrypted_text : %s\n", decrypted_text);
}