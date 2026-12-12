#include<stdio.h>
int main()
{double c,f;
scanf("%lf",&c);
f=c*9/5+32;
printf("%.2lf",f);
while(getchar()!='\n'){}
getchar();
return 0;
}
