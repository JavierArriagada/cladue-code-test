import express, { Request, Response, NextFunction } from 'express';
import axios, { AxiosRequestConfig } from 'axios';
import path from 'path';

const app = express();
const PORT = 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend:5000';

// Middleware para parsear JSON
app.use(express.json());
app.use(express.static('public'));

// Proxy para todas las peticiones /api/*
app.all('/api/*', async (req: Request, res: Response) => {
    const apiPath = req.path;
    const backendUrl = `${BACKEND_URL}${apiPath}`;

    console.log(`Proxying ${req.method} ${apiPath} -> ${backendUrl}`);

    try {
        const config: AxiosRequestConfig = {
            method: req.method,
            url: backendUrl,
            headers: {
                ...req.headers,
                host: new URL(BACKEND_URL).host,
            },
            data: req.body,
            params: req.query,
            maxRedirects: 0,
            validateStatus: () => true, // Aceptar cualquier status code
        };

        const response = await axios(config);

        // Copiar headers de respuesta
        Object.keys(response.headers).forEach(key => {
            if (key.toLowerCase() !== 'transfer-encoding') {
                res.setHeader(key, response.headers[key]);
            }
        });

        res.status(response.status).send(response.data);
    } catch (error) {
        console.error('Proxy error:', error);
        res.status(500).json({
            error: 'Error en el proxy',
            details: error instanceof Error ? error.message : 'Unknown error'
        });
    }
});

app.get('/', (req: Request, res: Response) => {
    res.sendFile(path.join(__dirname, '../public/index.html'));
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
    console.log(`Proxy enabled for /api/* -> ${BACKEND_URL}/api/*`);
});
