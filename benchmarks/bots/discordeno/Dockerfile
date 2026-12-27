FROM node:24-bookworm-slim
WORKDIR /bot
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --ignore-scripts
COPY main.js ./
ENV NODE_ENV=production NODE_EXTRA_CA_CERTS=/etc/ssl/certs/ca-certificates.crt DISCORD_TOKEN=MTEwMDAwMDAwMDAwMDAwMDAwMQ.bench0.not-a-real-token
# Without this, Node stops at about 4 GB.
CMD ["node", "--max-old-space-size=32000", "main.js"]
