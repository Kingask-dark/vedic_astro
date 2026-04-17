FROM node:20-alpine

WORKDIR /app

# Copy package files and install dependencies
COPY package.json package-lock.json* ./
RUN npm install

# Copy source code
COPY . .

# Expose port
EXPOSE 3000

# Run in development mode (use `npm run build && npm start` for production)
CMD ["npm", "run", "dev"]
