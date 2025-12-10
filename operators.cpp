#include<iostream>
using namespace std;
int main(){
    int  i=0,a,count=0;
    string word;
    char c;
    cout<<"enter the string :";
    cin>>word;
    cout<<"enter the character:";
    cin>>c;
    a=word.length();
    do{
        if (word[i]==c){
        count+=1;
    }
        i++;
    }while(i<a);
    cout<<"the number of characters "<<c<<" in "<<word<<" is "<<count;
}
