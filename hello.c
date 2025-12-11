#include <stdio.h>
#include <cs50.h>
int main(void)
{
    //name
    __STRING name = get_string("What is your name? ");
    //age
    int age = get_int("What is your age? ");
    //height
    char height = get_string("What is your height? ");

    //HomeTown
    char Home = get_string("What is your home address? ");

    //Phone Number
    int phonenumber = get_int("Can you please state your phone number? ");
    printf(" ");

}