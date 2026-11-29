#include<iostream>
using namespace std;


int main(){
  int k,m,cnt=0;
  for (int n=0;n<100;n++){
    m=n%10;
    if(!(n-m)/10*m){
      cout << n << endl;
      ++cnt;
    }
  }
  cout << cnt;
}
