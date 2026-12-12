#include<stdio.h>
int main(void)
{    int a;
    scanf("%d",&a);
    if((a%4==0&&a%100==0)||(a%400==0))
        printf("%d是闰年！");
    else
        printf("%d不是闰年");
    getchar();
    return 0;
}