# Real-Time Chat Application

A modern, real-time chat application built with FastAPI (backend) and React (frontend) featuring WebSocket communication and a beautiful UI.

## Features

- 💬 **Real-time Messaging**: WebSocket-based instant messaging
- 👤 **Simple Username System**: Enter any username to start chatting
- 🎨 **Modern UI**: Beautiful, responsive design with Tailwind CSS
- 🔄 **Live Updates**: Real-time message delivery and user presence
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🔄 **Username Switching**: Change username anytime without authentication

## Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **WebSockets**: Real-time bidirectional communication
- **Pydantic**: Data validation and settings management
- **Uvicorn**: ASGI server for running FastAPI

### Frontend
- **React 18**: Modern React with hooks and functional components
- **Tailwind CSS**: Utility-first CSS framework
- **Lucide React**: Beautiful, customizable icons

## Project Structure

```
myproject/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── run.py               # Server startup script
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── App.js          # Main application
│   │   └── index.css       # Global styles
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.js  # Tailwind configuration
└── README.md               # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8+ installed
- Node.js 16+ installed
- npm or yarn package manager

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server:**
   ```bash
   python run.py
   ```
   
   The backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```
   
   The frontend will be available at `http://localhost:3000`

## Usage

1. **Open your browser** and navigate to `http://localhost:3000`
2. **Enter any username** (minimum 2 characters)
3. **Start chatting** in the General Chat room
4. **Open multiple browser tabs** to test real-time messaging between users
5. **Change username** anytime using the "Change Username" button

## API Endpoints

### Chat
- `GET /chat-rooms` - Get available chat rooms
- `GET /messages/{room_id}` - Get messages for a room
- `WebSocket /ws/{room_id}/{username}` - Real-time chat connection

## Development

### Backend Development
- The backend uses in-memory storage for simplicity
- For production, consider using a database like PostgreSQL
- Add environment variables for configuration

### Frontend Development
- Uses React 18 with modern hooks
- Tailwind CSS for styling
- Responsive design with mobile-first approach
- WebSocket connection management with proper cleanup

## Production Considerations

- Use environment variables for configuration
- Implement proper database storage
- Add rate limiting
- Use HTTPS in production
- Implement proper error logging
- Add monitoring and health checks
- Consider using Redis for WebSocket connection management

## Troubleshooting

### Common Issues

1. **Backend won't start:**
   - Check if port 8000 is available
   - Ensure all dependencies are installed
   - Check Python version compatibility

2. **Frontend won't start:**
   - Check if port 3000 is available
   - Ensure Node.js version is compatible
   - Clear npm cache: `npm cache clean --force`

3. **WebSocket connection fails:**
   - Ensure backend is running on port 8000
   - Check browser console for errors
   - Verify CORS configuration

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Review the browser console and backend logs
3. Create an issue in the repository

---

**Happy Chatting! 🎉**
