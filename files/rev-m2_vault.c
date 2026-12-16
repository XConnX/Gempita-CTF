#include <stdio.h>
#include <string.h>
int main() {
    unsigned char enc[] = {11,42,63,53,39,51,45,12,6,3,53,36,19,122,98,48,60,36,127,16,42,117,60,24,39,124,43,26,123,112,62,126,60,34,17,34,116,44,96,56};
    char key[] = "LORENG";
    char in[128]; printf("Kod: "); if(!fgets(in,sizeof in,stdin)) return 1;
    in[strcspn(in,"\n")]=0; int n=strlen(in); if(n!=sizeof(enc)) {puts("DENIED");return 0;}
    for(int i=0;i<n;i++) if((in[i]^key[i%6])!=enc[i]) {puts("DENIED");return 0;}
    puts("ACCESS GRANTED"); return 0;
}