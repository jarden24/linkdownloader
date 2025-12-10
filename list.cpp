// Online C++ compiler to run C++ program online
#include <iostream>
using namespace std;
class Node
{
 public:
 int data;
 Node* next;
 Node (int value)
 {
 data = value;
 next = NULL;
 }
};
class LinkedList
{
 public:
 Node* head;
 LinkedList()
 {
 head = NULL;
 }
 void insertAtBeginning(int value)
 {
 Node* newNode = new Node(value);
 newNode->next = head;
 head= newNode;
 }
 void display()
 {
 if (head==NULL)
 {
 cout<<"The list is empty";
 return;
 }
 Node * temp=head;
 while(temp!=NULL)
 {
 cout<<temp->data<<"->";
 temp = temp->next;

 }
 cout<<"NULL"<<endl;
 }

};
int main()
{
 LinkedList list;
 list.insertAtBeginning(5);
 cout<<"The list is:";
 list.display();
 list.insertAtBeginning(10);
 cout<<"The list is:";
 list.display();
 list.insertAtBeginning(15);
 cout<<"The list is:";
 list.display();
}