# TaskFlow Test Plan (Sprint 1)

## Backend API (`/tasks`)
1. **GET /tasks - Success**
   - **Input:** HTTP GET request to `/tasks`.
   - **Expected Result:** Status 200, JSON array containing tasks with `id`, `title`, and `status`.
2. **GET /tasks - Not Found**
   - **Input:** HTTP GET request to invalid path (e.g., `/invalid`).
   - **Expected Result:** Status 404 Not Found.

## Frontend HTML (`index.html`)
1. **Board Structure Render**
   - **Input:** Load `frontend/index.html` in browser.
   - **Expected Result:** Renders title "TaskFlow Board" and three columns ("To Do", "In Progress", "Done") with task cards and tags.
2. **Card Content Validation**
   - **Input:** Inspect task cards in DOM.
   - **Expected Result:** Cards display correct titles, descriptions, and status tags matching mockup requirements.
