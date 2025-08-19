import React from "react";
function Course(props)
{
    return <h3> learn-{props.cname}</h3>
}
function Subject()
{
    const Sub1="React JS";
    return(
    <>
        <h1>Choose the subject</h1>
        <Course cname={Sub1}/>
    </>
);
}

export default Subject;