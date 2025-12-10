#include <iostream>
#include<string>
using namespace std;


int main() {
    int i;
    oombu:
    
    cout<<"enter a number from 1 to 5:";
    cin>>i;  
        
        if (i==4){
            cout<<"ans 4 varuthu da punda vera koodu punda movane"<<endl;
            goto oombu;
        }
        else{
            cout<<"tata bye bye";
        }
    
return 0;
}