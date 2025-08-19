import React, { useState } from 'react'

function HookDemo() {
    const[data,setData]=useState({username:'',password:''});
    const[form,setForm]=useState({username:'',password:''});
    const[submit,submitted]=useState(false);

    const printValues=(e)=>{
        e.preventDefault();
        setForm({
            username:data.username,password:data.password
        });
        submitted(true);
    };

    const updateField=(e)=>{
        setData({
            ...data,
            [e.target.name]:e.target.value
        });
    };
  return (
    <div className='HookContainer'> 
      <h1>React Hook Demo</h1>
      <form onSubmit={printValues} >
        Email ID: <input type='text' name='username' value={data.username} onChange={updateField}/>

        <br/> <br/>
        Password: <input type='password' name='password' value={data.password} onChange={updateField}/>
        
        <br/><br/>

        <button type='submit' className='btn btn-success'>Login</button>

        <br/><br/>

        Username: {submit?form.username:null}<br/><br/>
        Password: {submit?form.password:null}<br/><br/>
      </form>
    </div>
  )
}

export default HookDemo
