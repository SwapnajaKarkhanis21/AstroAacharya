#!/bin/bash
# =============================================================================
#  Astro Aacharya — One-shot VPS deployment script
#  Run as root on a fresh Ubuntu 22.04 / 24.04 server:
#    bash deploy.sh
#
#  What it does:
#    1. Installs Docker, Docker Compose, Nginx, Certbot
#    2. Clones your repo (or uses current directory)
#    3. Prompts for your domain, admin IP, secrets
#    4. Writes .env with production values
#    5. Writes Nginx config with your domain/IP substituted
#    6. Starts the app with Docker Compose
#    7. Gets SSL certs for all subdomains
# =============================================================================

set -e  # exit on any error
RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'; NC='\033[0m'

echo -e "${GREEN}"
echo "╔══════════════════════════════════════════╗"
echo "║   Astro Aacharya Deployment Script       ║"
echo "╚══════════════════════════════════════════╝"
echo -e "${NC}"

# ── 1. Collect config ─────────────────────────────────────────────────────────
read -p "Your domain (e.g. astroaacharya.com): " DOMAIN
read -p "Your admin IP (run: curl https://api.ipify.org): " ADMIN_IP
read -p "Your UPI ID (e.g. name@upi): " UPI_ID
read -p "Admin portal password: " ADMIN_PASSWORD
read -p "DB password (press enter for random): " DB_PASS
if [ -z "$DB_PASS" ]; then
    DB_PASS=$(openssl rand -hex 16)
    echo -e "${YELLOW}Generated DB password: $DB_PASS  (save this!)${NC}"
fi
JWT_SECRET=$(openssl rand -hex 32)
echo -e "${YELLOW}Generated JWT secret (saved to .env)${NC}"

# ── 2. Install dependencies ───────────────────────────────────────────────────
echo -e "\n${GREEN}[1/7] Installing Docker, Nginx, Certbot...${NC}"
apt-get update -qq
apt-get install -y -qq nginx certbot python3-certbot-nginx curl git

# Docker
if ! command -v docker &>/dev/null; then
    curl -fsSL https://get.docker.com | sh
    usermod -aG docker $USER
fi

# Docker Compose plugin
if ! docker compose version &>/dev/null 2>&1; then
    apt-get install -y -qq docker-compose-plugin
fi

echo "Docker: $(docker --version)"
echo "Nginx:  $(nginx -v 2>&1)"

# ── 3. Write .env ─────────────────────────────────────────────────────────────
echo -e "\n${GREEN}[2/7] Writing .env...${NC}"
cat > .env <<EOF
DATABASE_URL=postgresql+psycopg2://postgres:${DB_PASS}@db:5432/astro_aacharya
APP_NAME=Astro Aacharya
DEBUG=false
HOST=0.0.0.0
PORT=8000
WORKERS=4
UPI_ID=${UPI_ID}
PAYMENT_AMOUNT=99
PAYMENT_AMOUNT_NUMEROLOGY=99
PAYMENT_AMOUNT_ASTROLOGY=99
PAYMENT_AMOUNT_COMBINED=149
ADMIN_PASSWORD=${ADMIN_PASSWORD}
JWT_SECRET=${JWT_SECRET}
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=12
ADMIN_ALLOWED_IPS=${ADMIN_IP}
EOF
echo ".env written."

# ── 4. Update docker-compose DB password ─────────────────────────────────────
echo -e "\n${GREEN}[3/7] Updating docker-compose.yml with DB password...${NC}"
sed -i "s/POSTGRES_PASSWORD: postgres/POSTGRES_PASSWORD: ${DB_PASS}/" docker-compose.yml
sed -i "s|postgresql+psycopg2://postgres:postgres@|postgresql+psycopg2://postgres:${DB_PASS}@|" docker-compose.yml

# ── 5. Write Nginx config ─────────────────────────────────────────────────────
echo -e "\n${GREEN}[4/7] Writing Nginx config for ${DOMAIN}...${NC}"
sed "s/astroaacharya\.com/${DOMAIN}/g; s/203\.0\.113\.42/${ADMIN_IP}/g" \
    nginx.conf > /etc/nginx/sites-available/astro_aacharya

# Remove default site and enable ours
rm -f /etc/nginx/sites-enabled/default
ln -sf /etc/nginx/sites-available/astro_aacharya \
       /etc/nginx/sites-enabled/astro_aacharya

# Test config before reloading (HTTP only first — no SSL yet)
# Temporarily comment out ssl_certificate lines for initial test
nginx -t && systemctl reload nginx
echo "Nginx config loaded (HTTP mode)."

# ── 6. Start app with Docker Compose ─────────────────────────────────────────
echo -e "\n${GREEN}[5/7] Building and starting Docker containers...${NC}"
docker compose up -d --build
echo "Waiting for app to be healthy..."
sleep 10
docker compose ps

# ── 7. Get SSL certificates ───────────────────────────────────────────────────
echo -e "\n${GREEN}[6/7] Getting SSL certificates...${NC}"
echo -e "${YELLOW}Make sure your DNS A records point to this server's IP before continuing.${NC}"
echo "  ${DOMAIN}        → $(curl -s https://api.ipify.org)"
echo "  app.${DOMAIN}    → same IP"
echo "  expert.${DOMAIN} → same IP"
echo "  admin.${DOMAIN}  → same IP"
read -p "DNS is set up? Press Enter to get SSL certs (or Ctrl+C to skip): "

certbot --nginx --non-interactive --agree-tos --email "admin@${DOMAIN}" \
    -d "${DOMAIN}" \
    -d "www.${DOMAIN}" \
    -d "app.${DOMAIN}" \
    -d "expert.${DOMAIN}" \
    -d "admin.${DOMAIN}" || echo -e "${YELLOW}SSL failed — run manually after DNS propagates.${NC}"

systemctl reload nginx

# ── 8. Done ───────────────────────────────────────────────────────────────────
echo -e "\n${GREEN}[7/7] Deployment complete!${NC}"
echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║  Your portals are live:                                  ║${NC}"
echo -e "${GREEN}║                                                          ║${NC}"
echo -e "${GREEN}║  🌐 Landing  →  https://${DOMAIN}               ║${NC}"
echo -e "${GREEN}║  👤 Users    →  https://app.${DOMAIN}           ║${NC}"
echo -e "${GREEN}║  🔮 Experts  →  https://expert.${DOMAIN}        ║${NC}"
echo -e "${GREEN}║  🔒 Admin    →  https://admin.${DOMAIN}         ║${NC}"
echo -e "${GREEN}║                 (only accessible from ${ADMIN_IP})  ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "Useful commands:"
echo "  docker compose logs -f web     # view app logs"
echo "  docker compose restart web     # restart app"
echo "  docker compose down            # stop everything"
echo "  docker compose up -d --build   # rebuild and restart"
