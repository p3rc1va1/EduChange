import { createHashRouter, RouterProvider } from "react-router-dom";
import { StoreProvider } from "./state/store";
import Shell from "./components/Shell";
import Welcome from "./pages/Welcome";
import StudentHome from "./pages/StudentHome";
import LessonPage from "./pages/LessonPage";
import Practice from "./pages/Practice";
import TeacherHome from "./pages/TeacherHome";
import TeacherContent from "./pages/TeacherContent";
import TeacherRequests from "./pages/TeacherRequests";
import NotFound from "./pages/NotFound";

// Hash routing: GitHub Pages serves static files only, so deep links must not hit the server.
const router = createHashRouter([
  {
    element: <Shell />,
    children: [
      { path: "/", element: <Welcome /> },
      { path: "/student", element: <StudentHome /> },
      { path: "/student/lesson/:id", element: <LessonPage /> },
      { path: "/student/practice/:topic", element: <Practice /> },
      { path: "/teacher", element: <TeacherHome /> },
      { path: "/teacher/content", element: <TeacherContent /> },
      { path: "/teacher/requests", element: <TeacherRequests /> },
      { path: "*", element: <NotFound /> },
    ],
  },
]);

export default function App() {
  return (
    <StoreProvider>
      <RouterProvider router={router} />
    </StoreProvider>
  );
}
