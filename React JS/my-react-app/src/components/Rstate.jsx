import React,{Component} from 'react'
 export class Rstate extends Component{
    constructor(props){
        super(props);
        this.state=
        {
            course:"Java Fs",
            fee: 15000.00,
            duration:'45 days'
        };
        this.changeFees=this.changeFees.bind(this);
    }
    changeFees=()=>{
        this.setState({
            fee: 20000.00
            });
        }
        render(){
            return(
                <div className='StateContainer'>
                     <h1>React State</h1>
                    <p>
                        <pre>
                            Lorem ipsum dolor sit amet consectetur adipisicing elit. 
                            Voluptas ratione iusto sit enim, minus quam cum odit ea doloribus. 
                            Eaque repudiandae atque alias aliquam odit? Nesciunt officia ullam nulla reiciendis!
                        </pre>
                    </p>
                    <p>
                        <h2>
                            Course: {this.state.course}<br></br>
                            Fee: {this.state.fee}<br/>
                            Duration: {this.state.duration}
                        </h2>
                    </p>
                    <br/>
                    <button className='btn btn-danger' onClick={this.changeFees}>Change Fees</button>
                </div>
            )
        }
 }
 export default Rstate;