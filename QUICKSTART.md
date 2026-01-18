# Job Finder - Quick Start Guide

## 🚀 Get Started in 3 Minutes

### 1. Install Requirements
```bash
pip install requests
```

### 2. Run the Program
```bash
python3 job_finder.py
```

That's it! The program will:
- Create a configuration file on first run
- Search for jobs matching your criteria
- Analyze each position for compatibility
- Show detailed recommendations
- Export results to `job_search_results.json`

## 📊 Understanding Your Results

### Score Meanings
- **75+**: Highly Recommended - Apply now!
- **60-74**: Recommended - Good fit
- **45-59**: Consider carefully - Some concerns
- **Below 45**: Not recommended

### What's Analyzed
1. **Schedule Compatibility (35%)** - Does it work with 2-2-3 custody?
2. **Work Environment (35%)** - Is it structured and consistent?
3. **Skills Match (30%)** - Does it fit your background?

## ⚙️ Customization (Optional)

After first run, edit `job_finder_config.json` to:
- Change search radius
- Adjust salary range
- Add/remove skills
- Configure API keys for live job searches

## 🔑 Adding API Keys (Recommended)

For real-time job listings:

**Adzuna** (Free tier available)
1. Sign up: https://developer.adzuna.com/
2. Add keys to `job_finder_config.json`

**USAJobs** (Free for federal positions)
1. Request key: https://developer.usajobs.gov/APIRequest/Index
2. Add key to `job_finder_config.json`

## 📝 Sample Output

```
🎯 Operations Manager
🏢 Whirlpool Corporation
📍 Benton Harbor, MI
💰 $75,000 - $95,000

⭐ OVERALL SCORE: 74/100 - RECOMMENDED
   • Schedule Compatibility: 75/100
   • Environment Fit: 85/100
   • Skills Match: 60/100

✓ Standard business hours (compatible with custody)
✓ Structured environment with clear processes
✓ LEAN Manufacturing skills matched
```

## 🎯 Best Practices

1. **Run weekly** - New jobs appear constantly
2. **Focus on 75+ scores** - Best compatibility
3. **Read full descriptions** - Verify schedule details
4. **Check company culture** - Research on Glassdoor
5. **Be upfront about schedule** - Saves time for everyone

## 📖 Need More Info?

- Full documentation: `JOB_FINDER_README.md`
- Example config: `job_finder_config.example.json`
- Results data: `job_search_results.json`

## 💡 What Makes This Tool Special?

Unlike generic job searches, this analyzes:
- **Custody schedule compatibility**
- **ADHD-friendly work environments**
- **Management consistency**
- **Your unique manufacturing + hospitality background**
- **Future opportunities in your area**

## 🏢 Target Companies in Sawyer Area

**Manufacturing** (High compatibility)
- Whirlpool Corporation (Benton Harbor)
- Cook Group (Elkhart, IN)
- Lippert Components (Goshen, IN)

**Healthcare** (Medium-High compatibility)
- Lakeland Health (St. Joseph)
- Spectrum Health

**Remote** (High compatibility)
- Salesforce, tech companies
- Customer Success roles
- Operations Management

## ⚠️ Important Notes

- Program works WITHOUT API keys using sample data
- Schedule analysis is automated - verify in interviews
- Scores are guidance, not guarantees
- Your judgment > algorithm scores

## 🆘 Common Issues

**"No module named 'requests'"**
```bash
pip install requests
```

**"No jobs found"**
- Check internet connection
- Sample data should always work
- Add API keys for live searches

**All scores seem low**
- Review `job_finder_config.json`
- Some criteria may be too strict
- Consider which requirements are flexible

## 📞 Next Steps After Running

1. ✅ Review top recommendations (75+ scores)
2. 📋 Visit company career pages
3. 🔗 Set up LinkedIn job alerts
4. 📧 Customize resume for top matches
5. 🗓️ Schedule weekly job search time

---

**Ready to find your ideal job? Run it now:**
```bash
python3 job_finder.py
```

Good luck! 🍀
