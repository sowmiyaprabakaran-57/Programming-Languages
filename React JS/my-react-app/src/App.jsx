import React from 'react'
import './App.css'

function App() {
 const divStyle={
  marginTop:'20px',
  border:'2px solid red',
 }
 const name="Alice";
 const items=['Apple', 'Banana', 'Cherry'];
  return (
    <>
     <h1>Welcome to Vite + React</h1>

    <div className="container"style={divStyle}>
      <p>This is a paragraph inside a styled div.</p>
      <p style={{color:'red',font:'Arial'}}>Lorem ipsum dolor sit amet consectetur adipisicing elit. Quo nobis quae eaque odit adipisci harum eveniet quibusdam molestias voluptas reprehenderit nam tenetur, voluptates eius, possimus suscipit? Eius voluptates expedita et.</p>
      <h2 className="bg-danger">Data Injection</h2>
      <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Iste corporis pariatur eius qui amet similique vero. Nam dolores fugiat vero vitae quam. Neque ratione, saepe maiores odio minima assumenda veritatis.</p>
    <h2> Today is   {new Date().toLocaleDateString()}</h2>
    <ul>
      {
        items.map((item, index) => (
          <li key={index}>{item}</li>
        ))
      }
    </ul>
    </div>
    </>
  )
}

export default App