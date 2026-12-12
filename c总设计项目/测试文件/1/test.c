#include <stdio.h>
int main()
    {
        int a;
        scanf("%d",&a);
        if(a<100&&a>=90)
            printf("A");
        else if(a>=80)
            printf("B");
        else if(a>=70)
            printf("C");
        else if(a>=60)
            printf("D");
        else if(a>=0)
            printf("E");
        else
            printf("运行失败！");
        while(getchar()!='\n'){}
        getchar();
        return 0;
    }