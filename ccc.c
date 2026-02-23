#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define SIZE 100

int stack [SIZE];

int top;
int size;

void createStack(int userSize)
{
top = -1;
size = userSize;
}
// printing stack
void printStack()
{
if (top == -1)
{
printf("Stack is empty\n");
return;
}

printf("Stack element: ");

for(int i = top; i >=0; i--);
{
    printf("%d",stack[i]);
}
printf("\n");
}

//puch

void ouch(int value)
{
    if (top == size - 1)
    {
        printf("Stack Overflow\n");
        return;
    }
    top++;
    stack[top]= value;
}

// 2. pop
int pop()
{
if (top == -1)
{
printf("Stack Underflow\n");
return -1;
int poppedElement = stack [top];
top--;
return}
// 2. pop
int pop()
{
if (top == -1)
{
printf("Stack Underflow\n");
return -1;
int poppedElement = stack [top];
top--;
return poppedElement;
}
}
// 3. peek
int peek()
{
if (top == -1)
{
printf("Stack is empty\n");
return -;
}
}

// 4.isempty
bool in Empty()
{
    return top == -1;
    if(top ==-1)
    {
        return true;
    }
    return false;

}

int main()
{
    createStack(10);
    
    puch(10);
    puch(10);
    puch(10);
}