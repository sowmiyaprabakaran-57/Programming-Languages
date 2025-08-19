namespace ConsoleApp3
{
    class Stringincrement
    {
        public static void Main(String[] args)
        {
            Console.Write("Enter the string: ");
            String str=Console.ReadLine();
            String modifiedStr = "";
            foreach(char c in str)
            {
                char incrementChar = (char)(c + 1);
                if(char.IsUpper(incrementChar))
                {
                    incrementChar = char.ToUpper(incrementChar);

                }
                else
                {
                    incrementChar=char.ToLower(incrementChar);
                }
                modifiedStr += incrementChar;
            }
            Console.Write("Modified String is: "+modifiedStr);
        }
    }
}