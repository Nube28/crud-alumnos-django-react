import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
//import { Navigation } from "./components/Navigation";
import { TaskFormPage } from "./pages/TaskFormPage";
import { TasksPage } from "./pages/TasksPage";
//import { Toaster } from "react-hot-toast";

function App() {
  return (
    <BrowserRouter>
      <div className="container mx-auto">
        <Navigation />
        <Routes>
          {/* redirect to tasks */}
          <Route path="/" element={<div>Inicio</div>} />
          <Route path="/tasks" element={<TasksPage />} />
          {/* 
          <Route path="/tasks/:id" element={<TaskFormPage />} />
          <Route path="/tasks-create" element={<TaskFormPage />} />
          */}
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App