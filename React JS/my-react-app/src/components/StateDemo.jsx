import React from "react";
class StateDemo extends React.Component
{
    constructor()
    {
        super();
        this.state={display:false};
        this.toggleDisplay=this.toggleDisplay.bind(this);
    }
    toggleDisplay()
    {
        this.setState({display:!this.state.display})
    }
    render()
    {
        return(
            <div className="StateContainer"> 
            <h2>React State Demo</h2>
            {

                this.state.display?(
                    <div>
                        <p>
                            Lorem ipsum dolor sit amet consectetur adipisicing elit. Cum sunt nihil architecto illo sapiente, earum, pariatur in expedita minima hic at inventore nesciunt aut rerum. Eveniet impedit ipsam sunt molestias! <br/>
                            Lorem ipsum dolor sit amet consectetur, adipisicing elit. Soluta, nihil commodi? Pariatur, numquam accusantium eius incidunt id quis libero voluptatibus commodi animi laudantium molestiae quo! Officia minima aut dignissimos porro!<br/>
                            Lorem ipsum dolor sit amet consectetur adipisicing elit. Repudiandae atque voluptatem alias ea debitis laborum, qui similique cumque voluptates, fuga, ex exercitationem nobis sint id itaque voluptatum assumenda aut officiis.<br/>

                        </p>
                        <br/>
                        <button onClick={this.toggleDisplay}
                        className="btn btn-success"> Show Less</button>
                    </div>
                ):
                (
                    <div>
                    <p>
                        Lorem ipsum dolor sit amet consectetur adipisicing elit. Quisquam eveniet autem commodi. Quidem totam, voluptas fuga repellendus veritatis tempore excepturi cumque libero voluptate consequuntur maiores voluptatum sequi eius commodi vero!
                    </p>
                    <br/>
                        <button onClick={this.toggleDisplay}
                        className="btn btn-info">Show More</button>
                    </div>
                )
            }
            </div>
        )
    }
}
export default StateDemo