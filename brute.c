/* Brute-force U(N) for Erdős #896, N<=12: enumerate all pairs (A,B) of
   subsets of {1..N}, count uniquely represented products directly.
   Independent of milp.py. Usage: ./brute N */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
 int N=atoi(argv[1]);
 int maxm=N*N;
 int *cnt=malloc((maxm+1)*sizeof(int));
 int *stamp=calloc(maxm+1,sizeof(int));
 int *touched=malloc((maxm+1)*sizeof(int));
 int best=-1; unsigned bestA=0,bestB=0; int cur=1;
 unsigned total=1u<<N;
 for(unsigned Am=0;Am<total;Am++){
   int a[16],na=0; for(int i=0;i<N;i++) if(Am>>i&1) a[na++]=i+1;
   for(unsigned Bm=0;Bm<total;Bm++){
     int nt=0;
     for(int i=0;i<na;i++) for(int j=0;j<N;j++) if(Bm>>j&1){
       int m=a[i]*(j+1);
       if(stamp[m]!=cur){stamp[m]=cur;cnt[m]=0;touched[nt++]=m;}
       cnt[m]++;
     }
     int F=0; for(int t=0;t<nt;t++) if(cnt[touched[t]]==1) F++;
     if(F>best){best=F;bestA=Am;bestB=Bm;}
     cur++;
   }
 }
 printf("N=%d pairs=%u U(N)=%d A={",N,total*total,best);
 for(int i=0;i<N;i++) if(bestA>>i&1) printf("%d ",i+1);
 printf("} B={");
 for(int i=0;i<N;i++) if(bestB>>i&1) printf("%d ",i+1);
 printf("}\n");
 return 0;
}
