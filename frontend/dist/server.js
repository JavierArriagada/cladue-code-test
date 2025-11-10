"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = __importDefault(require("express"));
const axios_1 = __importDefault(require("axios"));
const path_1 = __importDefault(require("path"));
const app = (0, express_1.default)();
const PORT = 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend:5000';
app.use(express_1.default.static('public'));
app.get('/', (req, res) => {
    res.sendFile(path_1.default.join(__dirname, '../public/index.html'));
});
app.get('/api/backend-message', async (req, res) => {
    try {
        const response = await axios_1.default.get(`${BACKEND_URL}/api/message`);
        res.json(response.data);
    }
    catch (error) {
        console.error('Error connecting to backend:', error);
        res.status(500).json({
            error: 'No se pudo conectar al backend',
            details: error instanceof Error ? error.message : 'Unknown error'
        });
    }
});
app.get('/health', async (req, res) => {
    try {
        const response = await axios_1.default.get(`${BACKEND_URL}/health`);
        res.json({
            frontend: 'ok',
            backend: response.data
        });
    }
    catch (error) {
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
