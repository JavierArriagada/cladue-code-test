# Usar la imagen más reciente de Node
FROM node:20-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivos de package
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar el resto del código
COPY . .

# Exponer puerto
EXPOSE 3000

# Comando para ejecutar en modo desarrollo con hot reload
CMD ["npm", "run", "dev"]
