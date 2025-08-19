import {createServer} from 'http';

const server =createServer((req,res)=>{
    res.writeHead(200,{'Content-Type':'text/html'});
    res.end('<h1>Welcome to JS World ! </h1>');
});

server.listen(4000,()=>{
    console.log("Server Started at port: 40000");
    
});