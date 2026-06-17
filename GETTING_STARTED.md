# Getting Started: Your First GitHub Security Project

## Step 1: Create GitHub Repository

### 1a. Online Setup
1. Go to https://github.com/new
2. Repository name: `cybersec-learning`
3. Description: "Security tools and CTF write-ups for cybersecurity internship preparation"
4. Select: **Public** (employers want to see your work!)
5. Click "Create repository"

### 1b. Local Setup on Your Computer
```bash
# Navigate to where you want the project
cd ~/projects  (or any folder)

# Clone the repo you just created
git clone https://github.com/YOUR-USERNAME/cybersec-learning.git
cd cybersec-learning

# Initialize git (if you didn't clone)
# git init
# git remote add origin https://github.com/YOUR-USERNAME/cybersec-learning.git
```

---

## Step 2: Add Your Port Scanner

```bash
# Copy the port_scanner.py file into your repo folder
# (You should have port_scanner.py in the folder now)

# Copy the README.md file into your repo folder
# (README.md should be in the folder now)

# Check what files are in the folder
ls -la

# Output should show:
# port_scanner.py
# README.md
# .git/
```

---

## Step 3: Commit and Push to GitHub

```bash
# Check git status (see what's changed)
git status

# Add all files to staging
git add .

# Create a meaningful commit message
git commit -m "Add port scanner - first security tool for internship prep"

# Push to GitHub
git push origin main
# (If you get an error about 'main', try: git push origin master)

# Success! Your code is now on GitHub
```

---

## Step 4: Test the Script Locally

### Before running on network targets:

**Test on localhost (safe, your own computer):**
```bash
python3 port_scanner.py localhost
# or
python3 port_scanner.py 127.0.0.1
```

Expected output might show ports like:
- 22 (SSH) - if SSH is running
- 80 (HTTP) - if web server is running  
- 443 (HTTPS) - if secure web server is running

**Scan a limited range (faster for testing):**
```bash
python3 port_scanner.py localhost 20 25
python3 port_scanner.py localhost 80 80
```

### Run with help:
```bash
python3 port_scanner.py --help
```

---

## Step 5: Document Your Learning

Create a file called `LEARNING_NOTES.md` in your repo:

```markdown
# Port Scanner - Learning Notes

## What I Learned

### Concepts
- TCP/IP socket connections
- How port scanning identifies open services
- Difference between open, closed, and filtered ports

### Technical Skills
- Python socket module (`socket.AF_INET`, `socket.SOCK_STREAM`)
- Error handling with try/except
- Command-line argument parsing (`argparse`)
- Building functions with clear purposes

### Challenges & Solutions
1. **Problem:** Script hung when connecting to closed ports
   **Solution:** Added timeout with `sock.settimeout(1)`

2. **Problem:** Invalid hostnames crashed the script
   **Solution:** Added `socket.gaierror` exception handling

### Resources Used
- Python socket documentation
- TryHackMe "Networking" room
- YouTube video on TCP/IP fundamentals

## Next Steps
- [ ] Add multithreading for faster scans
- [ ] Implement banner grabbing (identify service versions)
- [ ] Add output to JSON format
```

Add and commit this:
```bash
git add LEARNING_NOTES.md
git commit -m "Add learning notes for port scanner project"
git push origin main
```

---

## Step 6: Share Your Work

### Your GitHub URL:
`https://github.com/YOUR-USERNAME/cybersec-learning`

### Show employers/mentors:
- Link to your GitHub repo
- Mention: "Built a port scanner to understand network reconnaissance"
- Be ready to explain the code (they might ask!)

---

## What Employers See

When someone visits your GitHub, they'll see:
```
cybersec-learning
├── port_scanner.py          ← Your working code
├── README.md                 ← Professional documentation
├── LEARNING_NOTES.md         ← Shows your learning process
└── .git/                      ← Git history (shows commitment!)
```

This demonstrates:
✅ You can write clean, documented code
✅ You understand security concepts
✅ You document your learning
✅ You're serious about the field

---

## Safety Reminders Before Scanning

⚠️ **LEGAL IMPORTANT:**

Before running this script anywhere other than localhost:

1. **Ask permission first** - Only scan systems you own
2. **No network scanning** - Don't scan your school/work network without approval
3. **Use ethical targets:**
   - Your own home router
   - HackTheBox labs
   - TryHackMe machines
   - Dedicated penetration testing labs

**Unauthorized scanning can result in:**
- Legal action
- School/work disciplinary action
- IP ban from networks

**Safe testing:**
```bash
# SAFE - test on your own machine
python3 port_scanner.py localhost

# SAFE - test on HackTheBox machine assigned to you
python3 port_scanner.py 10.10.10.5  (if you have permission)

# NOT SAFE - scanning without permission
python3 port_scanner.py 192.168.1.1  (router you don't own)
python3 port_scanner.py company.com  (external network)
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'socket'"
- Socket is built-in, but try: `python3 port_scanner.py --help`

### "Permission denied" on Linux/Mac
- Run: `chmod +x port_scanner.py`
- Then: `./port_scanner.py localhost`

### Git push fails
```bash
# Check remote is set correctly
git remote -v

# If missing, add it:
git remote add origin https://github.com/YOUR-USERNAME/cybersec-learning.git

# Try again
git push origin main
```

### Port scanner takes too long
- Reduce port range: `python3 port_scanner.py localhost 1 100`
- Increase timeout in code (modify `sock.settimeout(1)` to higher value)

---

## Next Projects After This

Once you finish this project:

1. **Password Strength Checker** (2-3 hours)
   - Validate passwords for complexity
   - Practice string manipulation
   - Use regular expressions

2. **HTTP Banner Grabber** (4-5 hours)
   - Connect to web servers
   - Extract service information
   - Identify running software versions

3. **Simple Vulnerability Scanner** (6-8 hours)
   - Combine previous tools
   - Check common misconfigurations
   - Generate a report

---

## Quick Reference

| Command | What it does |
|---------|-------------|
| `git status` | See what's changed |
| `git add .` | Prepare files to save |
| `git commit -m "message"` | Save with description |
| `git push origin main` | Upload to GitHub |
| `git log` | See commit history |
| `python3 port_scanner.py localhost` | Test the script |

---

**You're ready! Start here:**
1. Create GitHub repo
2. Add the files
3. Test it on localhost  
4. Push to GitHub
5. Write your learning notes
6. Show it off! 🚀

Questions? Check the README.md or your TryHackMe networking materials!
