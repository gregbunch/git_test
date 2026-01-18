# Job Finder for Sawyer, MI Area

A specialized job search tool designed to find positions that accommodate a 2-2-3 custody schedule with specific salary and work environment requirements.

## 🎯 Purpose

This tool helps find job opportunities that meet these specific criteria:
- **Location**: Within 40 miles of Sawyer, MI 49125
- **Salary**: $65,000 - $105,000+
- **Schedule**: Compatible with 2-2-3 custody arrangement (flexible with weekend/night requirements)
- **Environment**: Structured, consistent policies, ADHD-friendly
- **Background Match**: Manufacturing (LEAN, QA, Operations) and Hospitality Management experience

## ✨ Features

### 🔍 Multi-Source Job Search
- USAJobs API integration (federal positions)
- Adzuna API integration (optional, with API key)
- Sample data for demonstration
- Extensible architecture for additional sources

### 📊 Intelligent Analysis
- **Schedule Compatibility Scoring**: Analyzes job descriptions for schedule flexibility, shift requirements, and custody compatibility
- **Work Environment Assessment**: Evaluates company culture, management structure, and ADHD-friendliness
- **Skills Matching**: Matches your background in LEAN, QA, operations, hospitality, and management
- **Overall Compatibility Score**: Weighted scoring system (35% schedule, 35% environment, 30% skills)

### 🔮 Future Opportunity Prediction
- Industry trend analysis for Southwest Michigan
- Emerging opportunity identification
- Company insights and typical salary ranges
- Schedule compatibility by industry

### 📈 Comprehensive Reporting
- Detailed job-by-job analysis with scores and recommendations
- Summary statistics and breakdowns
- Industry insights report
- JSON export for further analysis

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Internet connection

### Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the program**:
   ```bash
   python job_finder.py
   ```

On first run, it will create a `job_finder_config.json` file with default settings.

## ⚙️ Configuration

### Basic Configuration

The program creates a `job_finder_config.json` file on first run. You can edit this file to customize:

```json
{
  "location": "Sawyer, MI 49125",
  "radius_miles": 40,
  "min_salary": 65000,
  "max_salary": 105000,
  "education": "BS in Business",
  "experience": [
    "Manufacturing (LEAN, QA, Operations)",
    "Hospitality Management"
  ],
  "skills": [
    "Problem Solving",
    "Customer Service",
    "Operations Management",
    "Quality Assurance",
    "LEAN Manufacturing",
    "Team Leadership"
  ],
  "schedule_requirements": {
    "custody_arrangement": "2-2-3",
    "flexibility_needed": true,
    "weekend_work_acceptable": "without_kids_only",
    "night_restrictions": "no_nights_with_kids"
  },
  "work_environment_preferences": {
    "consistent_policies": "required",
    "stable_management": "required",
    "adhd_friendly": true
  },
  "api_keys": {
    "adzuna_app_id": "",
    "adzuna_api_key": "",
    "rapidapi_key": ""
  }
}
```

### API Keys (Optional but Recommended)

To access real-time job listings from external APIs:

#### Adzuna API (Recommended)
1. Sign up at https://developer.adzuna.com/
2. Get your App ID and API Key
3. Add to `job_finder_config.json`:
   ```json
   "api_keys": {
     "adzuna_app_id": "your_app_id_here",
     "adzuna_api_key": "your_api_key_here"
   }
   ```

#### USAJobs API (For Federal Positions)
1. Request API key at https://developer.usajobs.gov/APIRequest/Index
2. Add to `job_finder_config.json`:
   ```json
   "api_keys": {
     "usajobs_key": "your_key_here"
   }
   ```

**Note**: The program works without API keys using sample data for demonstration purposes.

## 📖 How to Use

### Running a Search

```bash
python job_finder.py
```

The program will:
1. Load your configuration
2. Search multiple job sources
3. Analyze each job for compatibility
4. Generate detailed reports
5. Export results to `job_search_results.json`

### Understanding the Output

#### Overall Scores
- **90-100**: Excellent match - apply immediately
- **75-89**: Highly recommended - strong compatibility
- **60-74**: Recommended - good fit with minor concerns
- **45-59**: Consider with caution - significant compatibility questions
- **0-44**: Not recommended - major compatibility issues

#### Score Components

**Schedule Compatibility (35% weight)**
- Analyzes shift requirements
- Evaluates flexibility for custody schedule
- Identifies weekend/night work requirements
- Looks for remote/flexible work options

**Work Environment (35% weight)**
- Assesses company structure and culture
- Evaluates policy consistency
- Identifies ADHD-friendly characteristics
- Checks for management stability

**Skills Match (30% weight)**
- Matches your LEAN/QA/Operations experience
- Evaluates hospitality background applicability
- Assesses business education requirements
- Identifies transferable skills

### Sample Output

```
🎯 Operations Manager
🏢 Whirlpool Corporation
📍 Benton Harbor, MI
💰 $75,000 - $95,000
📅 Posted: 2026-01-18
🔗 https://careers.whirlpool.com/example

⭐ OVERALL SCORE: 82/100 - HIGHLY RECOMMENDED
   • Schedule Compatibility: 85/100
   • Environment Fit: 85/100
   • Skills Match: 75/100

📅 SCHEDULE ANALYSIS:
   ✓ Standard business hours (compatible with custody)
   ✓ Predictable schedule mentioned
   ✓ Day shift primary

🏢 WORK ENVIRONMENT:
   ✓ Structured environment with clear processes
   ✓ Process-oriented culture (consistency valued)
   ✓ Established company with likely consistent policies
   ✓ Problem-solving skills valued

✅ MATCHED SKILLS:
   • LEAN Manufacturing
   • Quality Assurance
   • Operations Management
   • Problem Solving
   • Team Leadership
```

## 🎓 Understanding the Analysis

### Schedule Compatibility Indicators

**Positive Signs (Higher Scores)**:
- "Flexible schedule"
- "Remote" or "hybrid" work
- "Business hours" or "day shift"
- "Monday-Friday"
- "Predictable schedule"

**Warning Signs (Lower Scores)**:
- "Rotating shifts"
- "On-call required"
- "24/7 coverage"
- "Night shift"
- "Weekend required"

### Work Environment Indicators

**Positive Signs**:
- "Structured environment"
- "Established processes"
- "Clear policies"
- Quality/LEAN focus
- Government/federal positions
- Large, established companies

**Warning Signs**:
- "Fast-paced startup"
- "Rapidly changing"
- "Dynamic environment"
- Excessive flexibility requirements

## 🗺️ Target Job Markets

### Primary Industries in Sawyer Area (40-mile radius)

1. **Manufacturing** (Benton Harbor, South Bend, Elkhart)
   - Whirlpool Corporation
   - Cook Group
   - Lippert Components
   - Applied Innovation

2. **Healthcare** (St. Joseph, South Bend)
   - Lakeland Health
   - Spectrum Health
   - Various medical practices

3. **Hospitality** (Harbor Country, New Buffalo)
   - Resorts and hotels
   - Four Winds Casino
   - Conference centers

4. **Remote Corporate Roles**
   - Customer Success
   - Operations Management
   - Business Analysis
   - Project Management

### Recommended Job Titles to Search

Based on your background, focus on:
- Operations Manager
- Quality Assurance Manager
- Process Improvement Specialist
- Manufacturing Manager
- Customer Success Manager
- Training and Development Manager
- Facilities Manager
- Project Manager
- Business Operations Manager
- Supply Chain Manager

## 🔮 Future Opportunities

The program analyzes these emerging trends:

1. **Supply Chain Resilience**: Growing demand for operations professionals
2. **Quality 4.0**: Digital transformation in quality management
3. **Remote Operations**: National companies hiring remote ops managers
4. **Healthcare Expansion**: Aging population driving healthcare growth
5. **Sustainable Manufacturing**: LEAN principles aligning with sustainability
6. **Operational Consulting**: Combined manufacturing + hospitality experience valued

## 📋 Best Practices

### For Job Applications

1. **Prioritize High-Scoring Matches** (75+)
   - These best fit your schedule and environment needs
   - Higher likelihood of long-term success

2. **Research Company Culture**
   - Check Glassdoor for management consistency reviews
   - Look for LEAN/process-oriented cultures
   - Verify schedule expectations during interviews

3. **Address Schedule Needs Proactively**
   - Be upfront about custody arrangement in early conversations
   - Frame as commitment to work-life balance
   - Emphasize reliability during available hours

4. **Leverage Your Unique Combination**
   - Manufacturing + Hospitality is rare and valuable
   - LEAN + Customer Service = Strong operations candidate
   - Business degree + Practical experience = Well-rounded

### For Ongoing Job Search

1. **Run Weekly Searches**
   ```bash
   python job_finder.py
   ```

2. **Set Up Company Alerts**
   - Visit target company career pages
   - Set up email alerts for new postings

3. **Network Strategically**
   - Connect with operations managers on LinkedIn
   - Join LEAN/Six Sigma groups
   - Attend Southwest Michigan business events

4. **Consider Transitional Roles**
   - May need to start at $65K to get into ideal company
   - Internal mobility often easier than external job search

## 🛠️ Customization and Extension

### Adding New Job Sources

The program is designed to be extensible. To add a new job source:

1. Add a new method to the `JobSearcher` class:
   ```python
   def search_new_source(self) -> List[Dict]:
       # Your implementation
       return jobs_list
   ```

2. Call it in `search_all_sources()`:
   ```python
   all_jobs.extend(self.search_new_source())
   ```

### Modifying Scoring Weights

In `JobAnalyzer.analyze_job()`, adjust these weights:

```python
overall_score = int(
    schedule_score * 0.35 +      # Adjust schedule importance
    environment_score * 0.35 +    # Adjust environment importance
    skills_score * 0.30           # Adjust skills importance
)
```

### Adding New Analysis Criteria

Add new scoring methods to `JobAnalyzer` class and incorporate into overall score.

## 📊 Output Files

### job_search_results.json
Complete job analysis results in JSON format. Useful for:
- Further data analysis
- Importing into spreadsheets
- Tracking applications over time
- Comparing search results across runs

### job_finder_config.json
Your personalized search configuration. Back this up and modify as needed.

## 🐛 Troubleshooting

### "No jobs found"
- Check internet connection
- Verify API keys (if using external APIs)
- Sample data should always load - check for Python errors

### "requests library not installed"
```bash
pip install requests
```

### API Rate Limits
- USAJobs: Typically generous for individual use
- Adzuna: Free tier has daily limits
- Add delays between searches if needed

### Low Scores for All Jobs
- Review `job_finder_config.json` criteria
- You may need to adjust expectations for salary or schedule
- Consider which criteria are flexible vs. mandatory

## 💡 Tips for Success

### ADHD-Friendly Job Search Strategies

1. **Use This Tool Regularly**: Consistency is easier than sporadic searching
2. **Set Calendar Reminders**: Weekly search schedule
3. **Track Applications**: Use the JSON export to maintain records
4. **One Application at a Time**: Focus on quality over quantity
5. **Leverage High-Scoring Matches**: They're filtered for environment fit

### Custody Schedule Considerations

1. **Be Specific in Interviews**: "I need to be off by 5pm on Monday, Tuesday, and every other weekend"
2. **Look for Shift Consistency**: Rotating shifts are challenging
3. **Remote Options**: Can provide schedule flexibility
4. **Consider Commute**: 40-mile radius might be 45-60 minute drive

### Transitioning from Hospitality

Your hospitality management experience is valuable but:
- Manufacturing roles may value it less initially
- Frame it as "operations in high-pressure environment"
- Emphasize customer service for client-facing roles
- Your LEAN experience is your strongest asset

## 🤝 Contributing

This tool was built for a specific use case but can be adapted for others. Ideas for enhancement:
- Additional API integrations
- Machine learning for better job matching
- Resume tailoring suggestions
- Application tracking system
- Interview preparation based on job requirements

## 📞 Support

For issues or questions:
1. Check this README thoroughly
2. Review the code comments in `job_finder.py`
3. Verify your configuration in `job_finder_config.json`
4. Check API documentation if using external services

## ⚖️ Legal and Ethical Considerations

- Respect API terms of service and rate limits
- Don't spam companies with applications
- Be honest about your availability and needs
- The analysis is a tool, not a guarantee
- Always verify job details on official company sites

## 🎯 Success Metrics

Track these over time:
- Number of applications submitted
- Interview conversion rate
- Focus on positions with 75+ overall score
- Are you finding jobs that meet your core needs?

## 📝 Version History

**Version 1.0** (2026-01-18)
- Initial release
- USAJobs API integration
- Adzuna API integration
- Sample data for demonstration
- Multi-factor analysis system
- Industry insights and future opportunity prediction
- JSON export functionality

## 🙏 Final Notes

Finding a job that accommodates custody requirements, provides good compensation, and offers a healthy work environment is challenging but absolutely possible. This tool is designed to help you focus your energy on the opportunities most likely to succeed.

**Remember**:
- Quality over quantity in applications
- Your combination of skills is valuable
- The right company will value work-life balance
- Be patient but persistent
- Use the high scores as confidence boosters

**Good luck with your job search!** 🍀

---

*This tool was created to help a single dad in Sawyer, MI find meaningful work that supports both career goals and family responsibilities. May it serve its purpose well.*
