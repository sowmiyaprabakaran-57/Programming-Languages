import React from 'react'
function EventsDemo() 
{
    function Show()
    {
        alert('Hi All, Good morning');
    }
    return(
        <div className='EventContainer'>
            <h2>EventsDemo</h2>
            <button onClick={Show} className='btn btn-success'>Greeting</button>
        </div>
    )
}

export default EventsDemo;