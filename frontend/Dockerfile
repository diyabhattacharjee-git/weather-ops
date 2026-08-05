# ---- Stage 1: Build the React app ----
FROM node:20-alpine AS build

WORKDIR /app

# Install dependencies first (same caching trick as backend)
COPY package*.json ./
RUN npm install

# Copy the rest of the source code and build
COPY . .
RUN npm run build
# This produces a /app/dist folder with static HTML/CSS/JS

# ---- Stage 2: Serve the built files with Nginx ----
FROM nginx:alpine

# Remove Nginx's default sample page
RUN rm -rf /usr/share/nginx/html/*

# Copy only the built static files from Stage 1
COPY --from=build /app/dist /usr/share/nginx/html

# Copy our custom Nginx config (routes /api to backend, handles React Router)
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]