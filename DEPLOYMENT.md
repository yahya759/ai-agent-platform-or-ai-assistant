# GitHub Deployment Guide 🚀

## Step-by-Step Instructions

### 1. Create a New Repository on GitHub

1. Go to [GitHub.com](https://github.com)
2. Click the **"+"** icon in the top-right corner
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `ai-agent-platform` (or your preferred name)
   - **Description**: "AI-powered platform with RAG, SQL, PDF processing and LangChain"
   - **Visibility**: Public or Private (your choice)
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

### 2. Link Your Local Repository to GitHub

Copy the commands from GitHub's "push an existing repository" section and run them:

```bash
# Replace YOUR_USERNAME and YOUR_REPO with your actual values
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

**Example** (if your username is "ahmed" and repo name is "ai-agent"):
```bash
git remote add origin https://github.com/ahmed/ai-agent.git
git branch -M main
git push -u origin main
```

### 3. Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files uploaded
3. Check that `.env` is NOT uploaded (it's in `.gitignore` for security)

### 4. Set Up Environment Variables in Production

If deploying to a cloud service (Heroku, Railway, Render, etc.):

**Option A: Add Environment Variables in Platform Settings**
- Go to your platform's dashboard
- Find "Environment Variables" or "Secrets" section
- Add each variable from your `.env` file

**Option B: Use a `.env.example` file** (Recommended for open source)

Create a template file for others to follow:

```bash
# Copy this to .env and fill in your actual values
OPENROUTER_API_KEY=your_api_key_here
DB_HOST=your_database_host
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_PORT=6543
PDF_PATH=/path/to/your/pdf.pdf
```

## 🔒 Security Checklist

Before deploying:

- ✅ `.env` file is in `.gitignore`
- ✅ No hardcoded API keys in code
- ✅ Database credentials are secure
- ✅ Sensitive paths are configurable

## 📦 Alternative: Deploy to Specific Platforms

### Deploy to Heroku

1. Install Heroku CLI
2. Run: `heroku login`
3. Run: `heroku create your-app-name`
4. Add environment variables:
   ```bash
  heroku config:set OPENROUTER_API_KEY=your_key
  heroku config:set DB_HOST=your_host
   # ... add all other env vars
   ```
5. Deploy: `git push heroku main`

### Deploy to Railway

1. Go to [railway.app](https://railway.app)
2. Connect your GitHub repository
3. Add environment variables in Railway dashboard
4. Railway will auto-deploy

### Deploy to Render

1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repo
4. Configure environment variables
5. Deploy

## 🎯 Post-Deployment Testing

After deployment, test your application:

**For FastAPI (vv.py):**
```bash
# If deployed to a web service
curl https://your-domain.com/ask?question="What is AI?"
```

**For local testing after cloning:**
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# Install dependencies
pip install -r requirements.txt

# Create .env file with your credentials
copy .env.example.env  # or manually create .env

# Run any script
python agent.py
```

## 📝 Common Issues

### Issue: `.env` file got uploaded accidentally

**Solution:**
```bash
# Remove it from git history
git rm --cached .env
git commit -m "Remove .env from tracking"
git push origin main

# The file will be deleted from repo but stays on your local machine
```

### Issue: Authentication failed when pushing

**Solution:**
- Use a Personal Access Token instead of password
- Go to GitHub Settings → Developer settings → Personal access tokens
- Generate a new token with `repo` scope
- Use the token as your password when pushing

### Issue: Large files error

**Solution:**
- Check file sizes in your project
- Use Git LFS for large files if needed
- Consider excluding large PDF files from repo

## 🌟 Next Steps

After successful deployment:

1. Share your repository URL
2. Add the repo link to your resume/CV
3. Include it in your portfolio
4. Contribute to open source AI projects
5. Keep updating and improving the code!

---

**Need Help?** Check the main [README.md](README.md) for usage instructions.
