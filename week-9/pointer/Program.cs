using System;

namespace HelloWorldApp
{
    class Program
    {
        static void IncrementValue(int x) //2 increment  value
        {
            x++;
            Console.WriteLine($"Inside IncrementValue: {x}"); 
        }

        static void IncrementRef(ref int x) //3 increment ref
        {
            x++;
            Console.WriteLine($"Inside IncrementRef : {x}");
        }
        static void Main() // 1 Main
        {
            int a  = 10;
            Console.WriteLine($"Before IncrementValue : {a}");
            IncrementValue(a);
            Console.WriteLine($"After IncrementValue : {a}");

            Console.WriteLine("------------");

            int b = 10;
            Console.WriteLine($"Before IncrementRef : {b}");
            IncrementRef(ref b);
            Console.WriteLine($"After IncrementRef : {b}");


        }
    }
}