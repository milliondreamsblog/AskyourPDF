# PDF Chat Frontend

## Setup

```bash
npm install
npm run dev
```

The app will run on `http://localhost:3000`

## Features

- Modern, responsive UI with beautiful gradients
- Drag-and-drop PDF upload
- Real-time chat interface
- Typing indicators
- Source attribution for answers
- Clear document management

## Tech Stack

- React 18
- Vite (fast build tool)
- Axios (HTTP client)
- Pure CSS (no UI framework needed)

## Development

```bash
# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Configuration

The API base URL is configured in `src/App.jsx`:
```javascript
const API_BASE_URL = 'http://localhost:8000';
```

Change this if your backend runs on a different port.

