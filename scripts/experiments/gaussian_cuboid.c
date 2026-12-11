/* Search perfect cuboids with all 7 lengths in Z[i] (docs/16 probe; Colman's question).
   Edges z = u+vi with |u|,|v| <= R, taken up to sign (z^2 is what matters).
   Pairs (z,w) with z^2+w^2 a square in Z[i]; triangles; then z^2+w^2+x^2 square.
   Usage: ./gaussian_cuboid R */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static int isq(ll n, ll *r){ if(n<0) return 0; ll s=(ll)sqrtl((long double)n); while(s*s>n) s--; while((s+1)*(s+1)<=n) s++; if(r)*r=s; return s*s==n; }
/* is X+iY a square in Z[i]? (0 counts) */
static int gsq(ll X, ll Y){ ll n; if(!isq(X*X+Y*Y,&n)) return 0; if((n+X)%2) return 0; return isq((n+X)/2,0)&&isq((n-X)/2,0); }
typedef struct {ll X,Y; int u,v;} G;
static int cmpi(const void*a,const void*b){int x=*(int*)a,y=*(int*)b;return x-y;}
int main(int c, char**v){ int R=atoi(v[1]); int N=0; G*g=malloc(sizeof(G)*(2*R+1)*(2*R+1));
  for(int u=0;u<=R;u++) for(int w=-R;w<=R;w++){ if(u==0&&w<=0) continue; g[N].u=u; g[N].v=w; g[N].X=(ll)u*u-(ll)w*w; g[N].Y=2LL*u*w; N++; }
  int **adj=malloc(sizeof(int*)*N); int *deg=calloc(N,sizeof(int)); int *cap=calloc(N,sizeof(int)); ll E=0;
  for(int i=0;i<N;i++){ adj[i]=0; }
  for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ ll X=g[i].X+g[j].X, Y=g[i].Y+g[j].Y; if(X==0&&Y==0) continue;
      if(gsq(X,Y)){ for(int k=0;k<2;k++){ int a=k?j:i,b=k?i:j; if(deg[a]==cap[a]){cap[a]=cap[a]?2*cap[a]:8; adj[a]=realloc(adj[a],sizeof(int)*cap[a]);} adj[a][deg[a]++]=b; } E++; } }
  for(int i=0;i<N;i++) if(deg[i]) qsort(adj[i],deg[i],sizeof(int),cmpi);
  fprintf(stderr,"R=%d elements=%d pairs=%lld\n",R,N,E); ll bricks=0, perf=0;
  for(int i=0;i<N;i++) for(int a=0;a<deg[i];a++){ int j=adj[i][a]; if(j<=i) continue;
    for(int b=a+1;b<deg[i];b++){ int k=adj[i][b]; if(k<=j) continue;
      if(!bsearch(&k,adj[j],deg[j],sizeof(int),cmpi)) continue;
      bricks++; ll X=g[i].X+g[j].X+g[k].X, Y=g[i].Y+g[j].Y+g[k].Y;
      if((X||Y) && gsq(X,Y)){ perf++; printf("PERFECT: %d%+di, %d%+di, %d%+di\n",g[i].u,g[i].v,g[j].u,g[j].v,g[k].u,g[k].v); }
      else if(bricks<=5) printf("brick: %d%+di, %d%+di, %d%+di\n",g[i].u,g[i].v,g[j].u,g[j].v,g[k].u,g[k].v); } }
  fprintf(stderr,"Gaussian Euler bricks (nondeg faces) = %lld, perfect (all 7 nonzero) = %lld\n",bricks,perf); return 0; }
