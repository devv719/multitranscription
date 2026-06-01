# Deployment Guide

Complete step-by-step guide to deploy AI Transcriber to production environments.

## Local Production Build

### 1. Build Frontend
```bash
cd frontend
npm install
npm run build
```

### 2. Backend Production Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create production .env
cat > .env << EOF
DEBUG=False
LOG_LEVEL=info
DATABASE_URL=sqlite:///./ai_transcriber.db
WHISPER_MODEL=small
USE_CUDA=auto
API_HOST=0.0.0.0
API_PORT=8000
API_CORS_ORIGINS=https://yourdomain.com
MAX_UPLOAD_SIZE=500000000
UPLOAD_DIR=./uploads
TEMP_DIR=./temp
EOF
```

### 3. Run Backend with Gunicorn
```bash
pip install gunicorn

gunicorn \
  -w 4 \
  -b 0.0.0.0:8000 \
  --timeout 300 \
  app.main:app
```

---

## Docker Deployment

### Prerequisites
- Docker & Docker Compose installed

### 1. Build Images
```bash
docker-compose build
```

### 2. Run Containers
```bash
docker-compose up -d
```

### 3. Check Status
```bash
docker-compose ps
docker-compose logs backend
```

### 4. Stop Services
```bash
docker-compose down
```

---

## AWS EC2 Deployment

### 1. Launch EC2 Instance
- **Image**: Ubuntu 22.04 LTS
- **Instance Type**: t3.medium (2GB RAM minimum)
- **Storage**: 30GB SSD
- **Security Group**: Allow ports 80, 443, 8000, 3000

### 2. SSH & Install Dependencies
```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Python, Node, FFmpeg
sudo apt-get install -y python3.11 python3.11-venv nodejs npm ffmpeg

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

### 3. Clone & Deploy
```bash
git clone <repo> ai-transcriber
cd ai-transcriber

# Create production env
cp backend/.env.example backend/.env
# Edit backend/.env with production settings

# Build & run
docker-compose build
docker-compose up -d
```

### 4. Setup Nginx Reverse Proxy
```bash
sudo apt-get install -y nginx

# Create config
sudo tee /etc/nginx/sites-available/default > /dev/null << 'EOF'
upstream backend {
    server localhost:8000;
}

server {
    listen 80;
    server_name _;

    client_max_body_size 500M;

    location /api {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
        proxy_read_timeout 300s;
    }

    location / {
        root /var/www/frontend;
        try_files $uri $uri/ /index.html;
    }
}
EOF

# Enable and start
sudo systemctl enable nginx
sudo systemctl restart nginx
```

### 5. Setup SSL with Let's Encrypt
```bash
sudo apt-get install -y certbot python3-certbot-nginx

sudo certbot --nginx -d yourdomain.com
```

### 6. Create Systemd Service (Optional)
```bash
sudo tee /etc/systemd/system/ai-transcriber.service > /dev/null << 'EOF'
[Unit]
Description=AI Transcriber
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/ai-transcriber
ExecStart=/usr/local/bin/docker-compose up
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl enable ai-transcriber
sudo systemctl start ai-transcriber
```

---

## DigitalOcean App Platform

### 1. Connect Repository
- Sign in to DigitalOcean
- Create new App
- Connect GitHub repository
- Authorize DigitalOcean

### 2. Configure Services

#### Backend Service
- **Source**: Repository
- **Build Command**: `pip install -r backend/requirements.txt`
- **Run Command**: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- **Environment Variables**:
  ```
  DEBUG=False
  DATABASE_URL=sqlite:///./ai_transcriber.db
  WHISPER_MODEL=small
  USE_CUDA=false
  ```
- **Expose**: Port 8000 (Internal)

#### Frontend Service
- **Source**: Repository
- **Build Command**: `cd frontend && npm install && npm run build`
- **Run Command**: `npm run preview -- --host 0.0.0.0 --port 8080`
- **Expose**: Port 8080 (HTTP)

### 3. Deploy
- Review configuration
- Click "Deploy"
- Monitor logs

---

## Heroku Deployment

### 1. Install Heroku CLI
```bash
npm install -g heroku
heroku login
```

### 2. Create Heroku App
```bash
heroku create ai-transcriber-prod
```

### 3. Set Buildpacks
```bash
heroku buildpacks:set heroku/python -a ai-transcriber-prod
```

### 4. Configure Environment
```bash
heroku config:set DEBUG=False -a ai-transcriber-prod
heroku config:set WHISPER_MODEL=small -a ai-transcriber-prod
heroku config:set USE_CUDA=false -a ai-transcriber-prod
```

### 5. Deploy
```bash
git push heroku main
```

### 6. Monitor
```bash
heroku logs --tail -a ai-transcriber-prod
```

---

## Monitoring & Maintenance

### Health Checks
```bash
# Check backend
curl http://localhost:8000/health

# Check frontend
curl http://localhost:3000
```

### Logs
```bash
# Docker
docker-compose logs -f backend
docker-compose logs -f frontend

# Systemd
journalctl -u ai-transcriber -f
```

### Database Backup
```bash
# Backup SQLite
cp ai_transcriber.db ai_transcriber.db.backup.$(date +%Y%m%d)

# Schedule daily backup
0 2 * * * cp /path/to/ai_transcriber.db /backup/ai_transcriber.db.backup.$(date +\%Y\%m\%d) 
```

### Update Application
```bash
# Pull latest code
git pull origin main

# Rebuild & restart
docker-compose build
docker-compose up -d
```

---

## Troubleshooting

### Service Won't Start
```bash
# Check logs
docker-compose logs backend

# Verify .env file
cat backend/.env

# Check ports
netstat -tuln | grep 8000
```

### Out of Memory
```bash
# Check memory usage
docker stats

# Reduce model size
# In .env: WHISPER_MODEL=tiny

# Restart services
docker-compose restart
```

### Database Issues
```bash
# Check database
sqlite3 ai_transcriber.db ".tables"

# Backup and recreate
mv ai_transcriber.db ai_transcriber.db.old
docker-compose restart backend
```

### Performance Issues
- Enable caching in Nginx
- Use CDN for frontend assets
- Optimize database queries
- Scale to more workers

---

## Security Checklist

- [ ] Set `DEBUG=False`
- [ ] Use strong CORS origins
- [ ] Enable HTTPS/SSL
- [ ] Set file upload limits
- [ ] Configure firewall rules
- [ ] Regular database backups
- [ ] Monitor error logs
- [ ] Keep dependencies updated
- [ ] Enable rate limiting
- [ ] Setup intrusion detection

---

## Performance Optimization

### Backend
```python
# Use connection pooling
# Pool size = (number of workers) + (max overflow)

# Enable compression
from fastapi.middleware import gzip
app.add_middleware(gzip.GZipMiddleware, minimum_size=1000)

# Add caching headers
from fastapi.responses import Response
@app.get("/api/data")
def get_data():
    return Response(content, headers={"Cache-Control": "max-age=3600"})
```

### Frontend
```javascript
// Code splitting
const AudioPlayer = React.lazy(() => import('./AudioPlayer'));

// Memoization
const MemoComponent = React.memo(MyComponent);

// Image optimization
import { Image } from 'next/image';
```

### Database
```python
# Add indexes
CREATE INDEX idx_created_at ON transcriptions(created_at);
CREATE INDEX idx_language ON transcriptions(language);

# Analyze query performance
EXPLAIN QUERY PLAN SELECT * FROM transcriptions WHERE language = 'en';
```

---

## Rollback Strategy

### Keep Previous Versions
```bash
# Tag releases
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0

# Create backup
docker-compose down
cp -r . ../ai-transcriber-backup
```

### Quick Rollback
```bash
# Stop current version
docker-compose down

# Switch to previous commit
git checkout <previous-commit-hash>

# Rebuild and restart
docker-compose build
docker-compose up -d
```

