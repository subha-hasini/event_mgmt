# frontend/Dockerfile (CRA-ready)
FROM node:18-alpine AS builder
WORKDIR /app

# copy package files first for cached installs
COPY package*.json ./ 

# for npm >=7 you can use --include=dev for explicitness
RUN npm install

# copy rest of the source
COPY . .

EXPOSE 3000

CMD ["node", "app.js"]

