import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import './App.css'
import App from './App.jsx'
import h1tag from './test.jsx'
import Calc from './calc.jsx'
import 'bootstrap/dist/css/bootstrap.min.css';
import Greeting from './components/FunctionComponent.jsx'
import Car from './components/ClassComponent.jsx'

import Subject from './components/Course.jsx'
import EventsDemo from './components/EventsDemo.jsx'
import StateDemo from './components/StateDemo.jsx'
import Rstate from './components/Rstate.jsx'
import FormDemo from './components/FormDemo.jsx'
import HookDemo from './components/HookDemo.jsx'
import Routing from './components/Routing.jsx'
import { ThemeProvider } from './context/ThemeContext.jsx'

const myelement=<h2>React JS Tutorial</h2>
const college ="KSR CT";
const element=<><br></br>
<h1>Multiple Elements</h1>
<p>Lorem, ipsum dolor sit amet consectetur adipisicing elit. Quisquam quo voluptatibus maxime fugiat! Quam nulla mollitia, sequi, doloribus commodi fugit ducimus cum voluptas aut repudiandae iure, vitae id porro minus!</p>
<hr/>
</>
createRoot(document.getElementById('root')).render(
  <StrictMode>
    <div style={{ padding: "20px" }}>
      {myelement}
      <br /><br /><hr />

      <h3>{college}</h3>
      <br /><br /><hr />

      {element}
      <br /><br /><hr />

      {typeof h1tag === 'function' ? <h1tag /> : h1tag}
      <br /><br /><hr />

      <Calc />
      <br /><br /><hr />

      <App />
      <br /><br /><hr />

      <Greeting />
      <br /><br /><hr />

      <Car />
      <br /><br /><hr />

      <Subject />
      <br /><br /><hr />

      <EventsDemo />
      <br /><br /><hr />

      <StateDemo />
      <br /><br /><hr />

      <Rstate />
      <br /><br /><hr />

      <FormDemo />
      <br /><br /><hr />

      <HookDemo />
      <br /><br /><hr />

      <Routing />
      <br /><br /><hr />

      <ThemeProvider/>

    </div>
  </StrictMode>
)
