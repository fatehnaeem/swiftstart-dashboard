# Streamlit Community Cloud Deployment Guide

## Step-by-Step Deployment Instructions

### Prerequisites
- GitHub account
- Streamlit Community Cloud account (free at share.streamlit.io)
- This repository pushed to GitHub

### Step 1: Prepare Your Repository

1. **Initialize Git** (if not already done):
```bash
cd swiftstart-dashboard
git init
git add .
git commit -m "Initial commit: Swiftstart Analytics Dashboard"
```

2. **Create a GitHub repository**:
   - Go to https://github.com/new
   - Create repo named `swiftstart-dashboard`
   - Copy the commands to push your local repo

3. **Push to GitHub**:
```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/swiftstart-dashboard.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. **Go to Streamlit Community Cloud**:
   - Visit https://share.streamlit.io/
   - Sign in with your GitHub account

2. **Create New App**:
   - Click **"New app"** button
   - App URL section:
     - Owner: `YOUR_USERNAME`
     - Repository: `swiftstart-dashboard`
     - Branch: `main`
     - Main file path: `app.py`
   - Click **"Deploy"**

3. **Wait for Deployment**:
   - Streamlit will build and deploy your app
   - Initial build takes 2-5 minutes
   - You'll see a live URL like:
     ```
     https://share.streamlit.io/YOUR_USERNAME/swiftstart-dashboard/main/app.py
     ```

### Step 3: Share Your Live Dashboard

**Your public URL** becomes:
```
https://share.streamlit.io/YOUR_USERNAME/swiftstart-dashboard/main/app.py
```

Add this to:
- ✅ Your CV/Resume
- ✅ LinkedIn profile
- ✅ Portfolio website
- ✅ GitHub profile

### Step 4: Continuous Updates

After initial deployment, any changes you push to GitHub will automatically redeploy:

```bash
# Make changes locally
git add .
git commit -m "Update dashboard features"
git push origin main
# App automatically redeploys! No additional steps needed.
```

## Important: Database & Data Files

### ✅ What's Included
- `swiftstart.db` - SQLite database (generated from bookings.csv)
- `bookings.csv` - Mock data (500 rows)
- Both files are in the repository and will be deployed

### ✅ How They Work
1. When app starts, it reads `swiftstart.db`
2. Database contains all 500+ booking records
3. No external API calls needed
4. Works completely offline after deployment

### 📌 Important
- Keep `swiftstart.db` in the repository root
- Keep `bookings.csv` for reference/regeneration
- The app doesn't need to recreate data each time

## Performance Considerations

### Deployment Region
- Streamlit Cloud uses US-based servers by default
- App loads fastest from US locations
- International access will be slightly slower

### Caching
- The app already caches database queries efficiently
- First load: ~5-10 seconds
- Subsequent interactions: < 1 second

### Limits (Free Tier)
- 1 GB storage (our app uses ~10 MB)
- 3 apps per account
- Sleeps after 30 mins of inactivity
- Wakes up on first access (~3 seconds)

## Troubleshooting Deployment

### Issue: "File not found: swiftstart.db"
**Solution**: Ensure `swiftstart.db` is committed to GitHub
```bash
git add swiftstart.db
git commit -m "Add database"
git push
```

### Issue: App crashes on deploy
**Solution**: Check the Streamlit Community Cloud logs:
1. Go to your deployed app
2. Click ⋮ (menu) → Settings
3. View logs for errors
4. Common issues:
   - Missing dependencies → Update requirements.txt
   - Wrong file paths → Use relative paths
   - Import errors → Test locally first

### Issue: Dashboard is slow
**Solution**: Streamlit Cloud may be waking up
- Free tier apps sleep after 30 mins
- First access takes ~3 seconds to wake up
- Usage will improve with Pro tier (optional)

### Issue: Changes not reflecting
**Solution**: Clear cache and redeploy
1. Push your changes to GitHub
2. Go to app settings → Reboot script
3. Or wait 5 minutes for automatic redeployment

## Customization After Deployment

### Live Edit Code
Without redeployment:
- Modify UI text/styling in `app.py`
- Streamlit hot-reloads automatically

### With Redeployment
- Add new analytics functions
- Change database queries
- Update dependencies in `requirements.txt`
- Push to GitHub → Automatically redeploys

## Monitoring Your Deployment

### Check App Health
Visit: https://share.streamlit.io/YOUR_USERNAME/swiftstart-dashboard/main/app.py
- Should load the dashboard immediately
- All charts should render
- Interactive filters should work

### View Logs
In Streamlit Community Cloud:
1. Select your app
2. Click "..." → "Settings"
3. Scroll to "Logs" section
4. View real-time logs

### Performance Analytics
Future Streamlit Pro features (optional):
- View app usage metrics
- See user interactions
- Get performance data

## Next Steps

1. ✅ Deploy to Streamlit Cloud
2. ✅ Test all interactive features
3. ✅ Add URL to your portfolio
4. ✅ Share with recruiters/interviewers
5. ✅ Consider upgrading to Pro for custom domain
6. ✅ Create GitHub badges for your README

## Example Portfolio Section

```markdown
### Swiftstart Analytics Dashboard
[Live Demo](https://share.streamlit.io/YOUR_USERNAME/swiftstart-dashboard/main/app.py)

Real-time analytics dashboard built with Streamlit & Plotly showing:
- 500+ mock booking records from a student consultation platform
- Interactive KPI metrics, revenue trends, and geographic insights
- Time series analysis, service popularity charts, and data filtering
- Deployed to Streamlit Community Cloud

**Stack**: Python, Streamlit, Plotly, Pandas, SQLite
**Code**: [GitHub](https://github.com/YOUR_USERNAME/swiftstart-dashboard)
```

---

**Questions?** Contact Streamlit support at support@streamlit.io
