import React from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import App from '../App';
import StateDemo from './StateDemo';
import FormDemo from './FormDemo';
import HookDemo from './HookDemo';

function Routing() {
  return (
    <div className='RoutingContainer'>
        <h1>Reat Router Demo</h1>
    <BrowserRouter>
      <nav className='navbar navbar-expand-lg bg-success'>
        <ul className='navbar-nav'>
          <li className='nav-item'>
            <Link to="/" className='nav-link text-white'>Home</Link>
          </li>
          <li className='nav-item'>
            <Link to="/states" className='nav-link text-white'>State</Link>
          </li>
          <li className='nav-item'>
            <Link to="/forms" className='nav-link text-white'>Form</Link>
          </li>
          <li className='nav-item'>
            <Link to="/hook" className='nav-link text-white'>Hook</Link>
          </li>
        </ul>
      </nav>

      <Routes>
        <Route exact path='/' element={<App />} />
     
        <Route path='/states' element={<StateDemo />} />
        <Route path='/forms' element={<FormDemo />} />
        <Route path='/hook' element={<HookDemo />} />
      </Routes>
    </BrowserRouter>
    </div>
  );
}

export default Routing;
