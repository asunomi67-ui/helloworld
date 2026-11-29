#include<bits/stdc++.h>
using namespace std;
int dp[1000],v[1000],w[1000];
int dpp(){
	int t,m;
	cin >> t >> m;
	for (int i=1;i<=m;i++){
		cin >> w[i] >>v[i];
	}
	for (int i=1;i<=m;i++){
		for(int j=t;j>=0;j--){
			if(w[i]<=j){
				dp[j]=max(dp[j-w[i]]+v[i],dp[j]);
			}
		}
	}
	return dp[t];
}

int main(){
	cout << dpp();
	cout << "hello world";
	return 0;
}
