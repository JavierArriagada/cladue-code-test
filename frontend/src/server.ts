import express, { Request, Response } from 'express';
import axios from 'axios';
import path from 'path';

const app = express();
const PORT = 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend:5000';

app.use(express.static('public'));

app.get('/', (req: Request, res: Response) => {
    res.sendFile(path.join(__dirname, '../public/index.html'));
});

app.get('/api/backend-message', async (req: Request, res: Response) => {
    try {
        const response = await axios.get(`${BACKEND_URL}/api/message`);
        res.json(response.data);
    } catch (error) {
        console.error('Error connecting to backend:', error);
        res.status(500).json({
            error: 'No se pudo conectar al backend',
            details: error instanceof Error ? error.message : 'Unknown error'
        });
    }
});

app.get('/health', async (req: Request, res: Response) => {
    try {
        const response = await axios.get(`${BACKEND_URL}/health`);
        res.json({
            frontend: 'ok',
            backend: response.data
        });
    } catch (error) {
        res.json({
            frontend: 'ok',
            backend: 'error',
            details: error instanceof Error ? error.message : 'Unknown error'
        });
    }
});

app.listen(PORT, '0.0.0.0', () => {
    console.log(`Frontend server running on http://0.0.0.0:${PORT}`);
    console.log(`Backend URL: ${BACKEND_URL}`);
});
