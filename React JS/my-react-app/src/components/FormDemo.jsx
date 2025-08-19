import React, { Component } from 'react'

export class FormDemo extends Component {
    constructor(props)
    {
        super(props)
        this.state={email:''};
        this.handleChange=this.handleChange.bind(this);
        this.handleSubmit=this.handleSubmit.bind(this);
    }
    handleChange(event)
    {
        this.setState({email:event.target.value});
    }
    handleSubmit(event)
    {
        alert('success:'+this.state.email);
        event.preventDefault(); //stops the default event/execution (like post)
    }
  render() {
    return (
      <div className='FormContainer'>
        <h1>React Form Demo</h1>
        <form onSubmit={this.handleSubmit}>
            Email ID: <input type='text' value={this.state.email}
                    onChange={this.handleChange}/>
                   
                    <br/>
                   <input type="submit" value="Submit" />
        </form>
      </div>
    )
  }
}

export default FormDemo
