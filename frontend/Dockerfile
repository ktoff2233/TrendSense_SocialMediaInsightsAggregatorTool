# Stage 1: Build the React app
FROM node:18 AS builder

WORKDIR /app

# Copy package.json and install dependencies
COPY package.json package-lock.json ./
RUN npm install

# Copy the entire project and build the React app
COPY . .
RUN npm run build 

# Stage 2: Serve the built React app using Nginx
FROM nginx:latest
COPY --from=builder /app/dist /usr/share/nginx/html  
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
