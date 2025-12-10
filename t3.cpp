#include <iostream>
using namespace std;


int main() {
 
int a = 10, b = 0;
try {
if (b == 0)
throw "Cannot divide by zero!";
cout << "Result: " << a / b << endl;
} catch (char const* msg) {
cout << "Error: " << msg << endl; 
}
return 0;

}
    

