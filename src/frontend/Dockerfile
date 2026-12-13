FROM node:22-alpine AS build

WORKDIR /app

COPY frontend/package*.json ./
RUN npm ci

COPY frontend/ .

ARG VITE_KEYCLOAK_URL=http://localhost:8080
ARG VITE_KEYCLOAK_REALM=meanwhile
ARG VITE_KEYCLOAK_CLIENT_ID=meanwhile-frontend
ARG VITE_COMMUNITY_API_URL=http://localhost:5000
ARG VITE_CONTENT_API_URL=http://localhost:5001

ENV VITE_KEYCLOAK_URL=$VITE_KEYCLOAK_URL
ENV VITE_KEYCLOAK_REALM=$VITE_KEYCLOAK_REALM
ENV VITE_KEYCLOAK_CLIENT_ID=$VITE_KEYCLOAK_CLIENT_ID
ENV VITE_COMMUNITY_API_URL=$VITE_COMMUNITY_API_URL
ENV VITE_CONTENT_API_URL=$VITE_CONTENT_API_URL

RUN npm run build

FROM nginx:alpine

COPY --from=build /app/dist /usr/share/nginx/html
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]