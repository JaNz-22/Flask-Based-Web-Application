const express = require('express');
const session = require('express-session');

const app = express();

// Middleware to parse JSON bodies
app.use(express.json());

// Session setup (ensure you have a session store configured)
app.use(session({
    secret: 'your_secret_key',
    resave: false,
    saveUninitialized: true,
    // store: your_session_store_here
}));

// Route to unlock the door
app.post('/unlock-door', (req, res) => {
    if (req.session.user && req.session.user.role === 'admin') {
        // Logic to unlock the door
        res.status(200).send({ message: 'Door unlocked' });
    } else {
        res.status(403).send({ message: 'Forbidden' });
    }
});

// Route to trigger the alarm
app.post('/trigger-alarm', (req, res) => {
    if (req.session.user && req.session.user.role === 'admin') {
        // Logic to trigger the alarm
        res.status(200).send({ message: 'Alarm triggered' });
    } else {
        res.status(403).send({ message: 'Forbidden' });
    }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
