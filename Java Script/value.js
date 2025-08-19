<html>
    <body>
        <script>
            var r = parseInt(prompt("Enter the number of elements:"));
            let arr = new Array(r);
            for (let i = 0; i < r; i++) {
                arr[i] = parseInt(prompt("Enter value for element " + (i + 1) + ":"));
            }
            console.log(arr); // You can see the values in the console
        </script>
    </body>
</html>
