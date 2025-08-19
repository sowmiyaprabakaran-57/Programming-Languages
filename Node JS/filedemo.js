// const { log }=require('console');
// const fs=require('fs');

// fs.readFile('text.txt','utf-8',(err,data)=>{   //To read a file
//     if(err)
//     {
//         console.log(err);
//     }
//     else
//     {
//         console.log(data);
        
//     }
// });


const fs=require('fs').promises;

async function writeFileDemo() {
    try{
        await fs.appendFile("text.txt", ' Hello World !','utf-8');
        console.log("File Created");
        
    }
    catch(err)
    {
        console.log(err);
        
    }
    
}writeFileDemo();