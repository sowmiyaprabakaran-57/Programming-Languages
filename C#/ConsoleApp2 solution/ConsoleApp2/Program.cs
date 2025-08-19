namespace ConsoleApp2
{
    class Program
    {
        public static void Main(string[] args)
        {
            double side;
            Console.Write("Enter the side 1: ");
            side = Console.Read();
            

            double area = side * side;
            Console.Write("Area of the square: "+area);
        }
    }
}
