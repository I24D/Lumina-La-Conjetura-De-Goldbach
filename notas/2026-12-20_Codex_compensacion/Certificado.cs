using System;
using System.Numerics;
public static class GoldbachAudit28 {
 static void Check(bool ok) { if(!ok) throw new Exception("certificate failed"); }
 static int[] v=new int[8];
 static int count,lo,hi;
 static int Weight(int t,int a,int b) {return t<=a?300-3*t:t<=b?200-3*t:0;}
 static int H(int k,int a,int b){
  int h=0;
  for(int mask=0;mask<(1<<k);mask++){
   int t=0,sgn=1;
   for(int j=0;j<k;j++) if((mask&(1<<j))!=0){t+=v[j];sgn=-sgn;}
   h+=sgn*Weight(t,a,b);
  }
  return h;
 }
 static void Parts(int k,int j,int left,int low){
  if(j==k-1){
   v[j]=left;int h=H(k,21,47);count++;
   if(k==3) for(int a=21;a<=22;a++) for(int b=46;b<=47;b++) Check(H(k,a,b)>=-100);
   lo=Math.Min(lo,h);hi=Math.Max(hi,h);return;
  }
  for(int i=low;i*(k-j)<=left;i++){v[j]=i;Parts(k,j+1,left-i,i);}
 }
 static void Prime(int p){for(int i=2;i*i<=p;i++) Check(p%i!=0);}
 static bool Le(int d,int n,int t){return BigInteger.Pow(d,100)<=BigInteger.Pow(n,t);}
 public static string Run(){
  string result="k profiles min300H max300H\n";
  for(int k=1;k<=6;k++){
   count=0;lo=99999;hi=-99999;Parts(k,0,100,1);
   result+=k+" "+count+" "+lo+" "+hi+"\n";
   if(k==3) Check(lo==-100);
  }
  foreach(int p in new int[]{3,101,103,191,193}) Prime(p);
  int x=3*101*103,y=191*193,N=x+y;
  Check(N%2==0 && 3*x>N && 3*y>N);
  Check(Le(3,N,21)&&!Le(101,N,21)&&Le(103,N,47)&&!Le(303,N,47)&&!Le(191,N,47));
  Check(!Le(101,x,21)&&Le(3,x,21)&&Le(103,x,47)&&!Le(303,x,47)&&!Le(191,y,47));
  result+="x="+x+" y="+y+" N="+N+" exact threshold tests OK\n";
  // log(7/2)=2 atanh(5/9), lower bound by positive partial sum
  long den=1;for(int j=1;j<=13;j+=2) den*=j;
  BigInteger sum=0;
  for(int j=1;j<=13;j+=2) sum+=2*(den/j)*BigInteger.Pow(5,j)*BigInteger.Pow(9,13-j);
  Check(28*sum>35*den*BigInteger.Pow(9,13));
  return result+"28 log(7/2)>35 OK";
 }
}

