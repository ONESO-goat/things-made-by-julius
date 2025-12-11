#include <stdio.h>
#include<iostream>
#include <string.h>

using namespace std;
 int space[3][3]= {{00, 01, 02}, {10, 11, 12}, {20, 21, 22}};
//int main()
string n1;
string n2;
int row;
bool tie;
int column;
char token = 'x';
void functionOne()


{
 
  string n1;
  string n2;
  cout<< "Enter your name player 1 : \n";
  //n1 = char(" ");
  //n2 = get_string(" ")
  getline(cin, n1);
  cout << "Enter your name player 2 : \n";
  getline(cin, n2);
  cout<<n1<< "is player1 so they will play first \n";
  cout<<n2<<"Is player2 so they'll be second to proceed\n";

  //cout<< "      |    \n";
  //cout<< "      |    |  \n";
  cout<<"     |    |  \n";
  cout<<" "<<space[0][0]<<"  |  "<<space[0][1]<<"  |  "<<space[0][2]<<"    \n";
  cout<< "____|____|_____ \n";
  cout<< "    |    |  \n";
  cout<<" "<<space[1][0]<<"  |  "<<space[1][1]<<"  |  "<<space[1][2]<<"  \n";
  //cout<< "      |    |  \n";
  cout<< "____|____|_____ \n";
  cout<<"     |    |\n";
  cout<<" " <<space[2][0]<<" |  "<<space[2][1]<<"  |  "<<space[2][2]<<"   \n";
  cout<<"     |    |\n";



}

void functionTwo()
{

  int digit;
  if(token=='x')
  {
    cout<<n1<<"please enter player 1";
    cin>>digit;
  }
  if(token == 'O')
  {
    cout<<n1<<"please enter player 2";
    cin>>digit;
  }

  if(digit==1)
  {
    row=0;
    column=0;
    //if(n1)
    //cout<<"x" space
  }

  if(digit==2)
  {
    row = 0;
    column = 1;
  }
  
  if(digit==3)
  {
    row = 0;
    column = 2;
  }
  if(digit==4)
  {
    row = 1;
    column = 0;
  }
  if(digit==5){
    row = 1;
    column= 1;
  }
  if(digit==6){
    row = 1;
    column= 2;
  }  if(digit==7){
    row = 2;
    column= 0;
  }  if(digit==8){
    row = 2;
    column= 1;
  }  if(digit==9){
    row = 2;
    column= 2;}

    else{
      cout<<"invalid !!!"<<endl;    }

      if(token=='x' && space[row][column] != 'x' && space[row][column] !='o')
      //if x is not there at a particular position 
      {space[row][column]='x';
      token='o';
    }
    else if(token =='o' && space[row][column] != 'x' && space[row][column] != 'o')
    {
      space[row][column]='o';
      token='x';
    }
    else{
      cout<<"There is no empty space"<< endl;
      functionTwo();
    }
}
bool functionThree()
{
  for(int i =0; i<3; i++)
  {
    if(space[i][0]==space[i][1] && space[i][0]==space[i][2] || space[0][i] && space[0][1] == space[2][1]) 
    //if(space[i][0]==space[i][1] && space[i][0]==space[i][2] ||ace[0])[i] 
    return true;
  }
  if(space[0][0]==space[1][1] && space[1][1]==space[2][2] || space[0][2]==space[1][1] && space[1][1] == space[2][0])
  {
    return true;
  }
  for(int i=0; i<3;i++)
  {
    for(int j=0; j<3;j++)
    {
      if(space[i][j] != 'x' && space[i][j] != '0')
      {
        return false;
      }
    }
  }
  tie = true;
  return false;

  
}
int main(){
  while(!functionThree)
  {
    functionOne();
    functionTwo();
    functionThree();

  }
  if(token = 'x' && tie == false)
  {
    cout<<n1<<"Wins"<<endl;
  }
  else if(token == 'o' && tie == false)
  {
    cout<<n2<<"Wins"<<endl;
  }
  else{
    cout<<"It's a draw"<<endl;
  }

}