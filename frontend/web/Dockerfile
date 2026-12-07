FROM node:26.13.1-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
FROM node:26.13.1-alpine
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY server.mjs .
USER node
CMD ["node","server.mjs"]
