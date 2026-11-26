# SHAHI TIMER

A customizable web timer with visual countdown and alarm sounds.

## Quick Start (Local)
1. Open `timer/index.html` in any modern web browser
2. Set your desired time using Hours/Minutes/Seconds or quick presets
3. Choose an alarm sound from the dropdown
4. Click **Start** — the circular progress ring counts down
5. When time's up, the screen flashes red and your selected sound plays

## Features
- ✅ Custom time setting (Hours, Minutes, Seconds)
- ✅ One-click presets (1m, 5m, 10m, 15m, 25m Pomodoro)
- ✅ Circular visual progress ring
- ✅ 4 alarm sound options (Digital, Chime, Beep, Siren) — works offline via Web Audio API
- ✅ Persistent timer state (remembers your last setting)
- ✅ Test sound button preview

## Deploying to Make `shahitimer.com` Work

### Option 1: Netlify (Easiest, free)
1. Go to [netlify.com/drop](https://www.netlify.com/drop)
2. Drag-and-drop the entire `timer/` folder (or just `index.html`) onto the drop zone
3. Netlify will give you a temporary URL like `xyz123.netlify.app`
4. In your domain registrar (Namecheap, GoDaddy, etc.):
   - Go to your domain `shahitimer.com` DNS settings
   - Add an **A record** pointing to Netlify's IP addresses (or use Netlify's DNS)
   - Or add a **CNAME** pointing to your Netlify subdomain
5. In Netlite dashboard: Settings → Domain management → Add custom domain `shahitimer.com`

### Option 2: GitHub Pages
1. Create a new repo on GitHub
2. Upload `timer/index.html` (and `timer.py` if keeping Python backup)
3. Go to repo Settings → Pages → Source: `main` branch / `/(root)`
4. Your site will be at `username.github.io/repo-name`
5. Follow same DNS steps as Netlify to point `shahitimer.com`

### Option 3: Vercel
1. Go to [vercel.com](https://vercel.com) and import your project
2. Vercel auto-detects HTML files
3. Add custom domain `shahitimer.com` in Settings → Domains

### Option 4: Local Network Access (no domain registration needed)
If you just want `shahitimer.com` to resolve on your own computer:
1. Edit your hosts file:
   - Windows: `C:\Windows\System32\drivers\etc\hosts`
   - Add line: `127.0.0.1 shahitimer.com`
2. Open `http://shahitimer.com` in your browser
3. It will load `C:\Users\DELL\timer\index.html` locally

## Running the Python Version
```powershell
python C:\Users\DELL\timer\timer.py
# Or with a duration:
python C:\Users\DELL\timer\timer.py 10   # 10 seconds
python C:\Users\DELL\timer\timer.py 5:30   # 5 minutes 30 seconds
```

## License
Free to use and modify. Enjoy your SHAHI TIMER! 🎯