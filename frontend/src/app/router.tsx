import { createBrowserRouter } from "react-router-dom";
import StatusPage from "../pages/StatusPage";

export const router = createBrowserRouter([
	{ path: "/", element: <StatusPage /> },
]);
