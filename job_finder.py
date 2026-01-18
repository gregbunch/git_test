#!/usr/bin/env python3
"""
Job Finder for Sawyer, MI Area
A specialized job search tool for finding positions that accommodate
a 2-2-3 custody schedule with specific salary and work environment requirements.
"""

import json
import os
import re
from datetime import datetime
from typing import Dict, List, Optional
import math

try:
    import requests
except ImportError:
    print("Warning: requests library not installed. Run: pip install requests")
    requests = None


class JobFinderConfig:
    """Configuration for job search parameters"""

    def __init__(self, config_file: str = "job_finder_config.json"):
        self.config_file = config_file
        self.load_config()

    def load_config(self):
        """Load configuration from file or use defaults"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                config = json.load(f)
        else:
            config = self.get_default_config()
            self.save_config(config)

        self.location = config.get('location', 'Sawyer, MI 49125')
        self.radius_miles = config.get('radius_miles', 40)
        self.min_salary = config.get('min_salary', 65000)
        self.max_salary = config.get('max_salary', 105000)
        self.education = config.get('education', 'BS in Business')
        self.experience = config.get('experience', [
            'Manufacturing (LEAN, QA, Operations)',
            'Hospitality Management'
        ])
        self.skills = config.get('skills', [
            'Problem Solving',
            'Customer Service',
            'Operations Management',
            'Quality Assurance',
            'LEAN Manufacturing',
            'Team Leadership'
        ])
        self.schedule_requirements = config.get('schedule_requirements', {
            'custody_arrangement': '2-2-3',
            'flexibility_needed': True,
            'weekend_work_acceptable': 'without_kids_only',
            'night_restrictions': 'no_nights_with_kids'
        })
        self.work_environment_preferences = config.get('work_environment_preferences', {
            'consistent_policies': 'required',
            'stable_management': 'required',
            'adhd_friendly': True
        })
        self.api_keys = config.get('api_keys', {})

    def get_default_config(self) -> Dict:
        """Return default configuration"""
        return {
            'location': 'Sawyer, MI 49125',
            'radius_miles': 40,
            'min_salary': 65000,
            'max_salary': 105000,
            'education': 'BS in Business',
            'experience': [
                'Manufacturing (LEAN, QA, Operations)',
                'Hospitality Management'
            ],
            'skills': [
                'Problem Solving',
                'Customer Service',
                'Operations Management',
                'Quality Assurance',
                'LEAN Manufacturing',
                'Team Leadership'
            ],
            'schedule_requirements': {
                'custody_arrangement': '2-2-3',
                'flexibility_needed': True,
                'weekend_work_acceptable': 'without_kids_only',
                'night_restrictions': 'no_nights_with_kids'
            },
            'work_environment_preferences': {
                'consistent_policies': 'required',
                'stable_management': 'required',
                'adhd_friendly': True
            },
            'api_keys': {
                'adzuna_app_id': '',
                'adzuna_api_key': '',
                'rapidapi_key': ''
            }
        }

    def save_config(self, config: Dict):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(config, indent=2, fp=f)


class JobSearcher:
    """Main job search functionality"""

    def __init__(self, config: JobFinderConfig):
        self.config = config
        # Sawyer, MI coordinates
        self.base_lat = 41.8894
        self.base_lon = -86.5992

    def calculate_distance(self, lat: float, lon: float) -> float:
        """Calculate distance in miles between two points"""
        # Haversine formula
        R = 3959  # Earth's radius in miles

        lat1_rad = math.radians(self.base_lat)
        lat2_rad = math.radians(lat)
        delta_lat = math.radians(lat - self.base_lat)
        delta_lon = math.radians(lon - self.base_lon)

        a = (math.sin(delta_lat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) *
             math.sin(delta_lon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return R * c

    def search_usajobs(self) -> List[Dict]:
        """Search USAJobs API for federal positions"""
        if not requests:
            return []

        print("Searching USAJobs (Federal positions)...")

        url = "https://data.usajobs.gov/api/search"

        # Search within Michigan and nearby states
        params = {
            'Keyword': 'operations OR management OR quality OR manufacturing',
            'LocationName': 'Michigan',
            'ResultsPerPage': 25
        }

        headers = {
            'Host': 'data.usajobs.gov',
            'User-Agent': 'JobFinderApp/1.0 (Contact: job.seeker@example.com)',
            'Authorization-Key': self.config.api_keys.get('usajobs_key', '')
        }

        try:
            response = requests.get(url, params=params, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                jobs = []

                for item in data.get('SearchResult', {}).get('SearchResultItems', []):
                    job_data = item.get('MatchedObjectDescriptor', {})

                    # Extract salary information
                    salary_min = job_data.get('PositionRemuneration', [{}])[0].get('MinimumRange', 0)
                    salary_max = job_data.get('PositionRemuneration', [{}])[0].get('MaximumRange', 0)

                    if salary_min and (salary_min >= self.config.min_salary * 0.9):
                        jobs.append({
                            'title': job_data.get('PositionTitle', 'N/A'),
                            'company': job_data.get('OrganizationName', 'Federal Government'),
                            'location': job_data.get('PositionLocationDisplay', 'N/A'),
                            'salary_min': salary_min,
                            'salary_max': salary_max,
                            'description': job_data.get('UserArea', {}).get('Details', {}).get('JobSummary', ''),
                            'url': job_data.get('PositionURI', ''),
                            'source': 'USAJobs',
                            'posted_date': job_data.get('PublicationStartDate', '')
                        })

                print(f"  Found {len(jobs)} federal positions")
                return jobs
            else:
                print(f"  USAJobs API returned status {response.status_code}")
                return []
        except Exception as e:
            print(f"  Error searching USAJobs: {str(e)}")
            return []

    def search_adzuna(self) -> List[Dict]:
        """Search Adzuna API"""
        if not requests:
            return []

        app_id = self.config.api_keys.get('adzuna_app_id', '')
        api_key = self.config.api_keys.get('adzuna_api_key', '')

        if not app_id or not api_key:
            print("Adzuna API credentials not configured (optional)")
            return []

        print("Searching Adzuna...")

        url = f"https://api.adzuna.com/v1/api/jobs/us/search/1"

        params = {
            'app_id': app_id,
            'app_key': api_key,
            'where': 'Sawyer, MI',
            'distance': self.config.radius_miles,
            'salary_min': self.config.min_salary,
            'results_per_page': 50,
            'content-type': 'application/json'
        }

        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                jobs = []

                for job in data.get('results', []):
                    jobs.append({
                        'title': job.get('title', 'N/A'),
                        'company': job.get('company', {}).get('display_name', 'N/A'),
                        'location': job.get('location', {}).get('display_name', 'N/A'),
                        'salary_min': job.get('salary_min', 0),
                        'salary_max': job.get('salary_max', 0),
                        'description': job.get('description', ''),
                        'url': job.get('redirect_url', ''),
                        'source': 'Adzuna',
                        'posted_date': job.get('created', '')
                    })

                print(f"  Found {len(jobs)} positions")
                return jobs
            else:
                print(f"  Adzuna API returned status {response.status_code}")
                return []
        except Exception as e:
            print(f"  Error searching Adzuna: {str(e)}")
            return []

    def get_sample_jobs(self) -> List[Dict]:
        """Return sample job listings for demonstration"""
        print("Loading sample job data (API integration ready for real searches)...")

        return [
            {
                'title': 'Operations Manager',
                'company': 'Whirlpool Corporation',
                'location': 'Benton Harbor, MI',
                'salary_min': 75000,
                'salary_max': 95000,
                'description': 'Lead manufacturing operations with focus on LEAN principles, quality assurance, and team development. Manage day shift operations with occasional weekend coverage. Strong emphasis on process consistency and structured management approach.',
                'url': 'https://careers.whirlpool.com/example',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'Day shift primary, some weekend flexibility needed'
            },
            {
                'title': 'Quality Assurance Manager',
                'company': 'Lakeland Health',
                'location': 'St. Joseph, MI',
                'salary_min': 68000,
                'salary_max': 88000,
                'description': 'Healthcare quality management role focusing on process improvement, compliance, and patient safety. Traditional business hours with on-call rotation. Structured environment with clear policies and procedures.',
                'url': 'https://www.lakelandhealth.org/careers',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'M-F business hours, occasional on-call'
            },
            {
                'title': 'Customer Success Manager',
                'company': 'Salesforce (Remote)',
                'location': 'Remote - Michigan',
                'salary_min': 80000,
                'salary_max': 105000,
                'description': 'Drive customer satisfaction and retention through strategic relationship management. Flexible work schedule with core business hours. Company known for structured processes and employee support programs including ADHD accommodations.',
                'url': 'https://salesforce.careers.com/example',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'Remote flexible, core business hours'
            },
            {
                'title': 'Process Improvement Specialist',
                'company': 'Cook Group',
                'location': 'Elkhart, IN',
                'salary_min': 70000,
                'salary_max': 90000,
                'description': 'Medical device manufacturing process improvement role utilizing LEAN and Six Sigma methodologies. Work with cross-functional teams to enhance quality and efficiency. Day shift with structured project timelines.',
                'url': 'https://www.cookgroup.com/careers',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'Day shift, structured project work'
            },
            {
                'title': 'Facilities Operations Manager',
                'company': 'Four Winds Casino',
                'location': 'New Buffalo, MI',
                'salary_min': 65000,
                'salary_max': 82000,
                'description': 'Oversee facilities operations including maintenance, safety, and vendor management. Hospitality background valued. Rotating schedule including some weekend shifts. Fast-paced environment requiring adaptability.',
                'url': 'https://www.fourwindscasino.com/careers',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'Rotating schedule, weekends required',
                'warning': 'Schedule may conflict with custody arrangement'
            },
            {
                'title': 'Project Manager - Manufacturing',
                'company': 'Applied Innovation',
                'location': 'South Bend, IN',
                'salary_min': 72000,
                'salary_max': 95000,
                'description': 'Lead manufacturing projects from conception through implementation. Strong emphasis on stakeholder communication and timeline management. Monday-Friday schedule with predictable hours.',
                'url': 'https://appliedinnovation.com/careers',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'M-F standard hours, predictable'
            },
            {
                'title': 'Training and Development Manager',
                'company': 'Lippert Components',
                'location': 'Goshen, IN',
                'salary_min': 68000,
                'salary_max': 85000,
                'description': 'Develop and deliver training programs for manufacturing workforce. Create consistent training materials and assess effectiveness. Structured role with established processes. Experience with adult learning and operational training preferred.',
                'url': 'https://www.lci1.com/careers',
                'source': 'Sample Data',
                'posted_date': datetime.now().isoformat(),
                'schedule_notes': 'Day shift, some travel for training delivery'
            }
        ]

    def search_all_sources(self) -> List[Dict]:
        """Search all available job sources"""
        all_jobs = []

        # Add real API searches
        all_jobs.extend(self.search_usajobs())
        all_jobs.extend(self.search_adzuna())

        # Add sample data for demonstration
        all_jobs.extend(self.get_sample_jobs())

        return all_jobs


class JobAnalyzer:
    """Analyze jobs for compatibility with requirements"""

    def __init__(self, config: JobFinderConfig):
        self.config = config

    def calculate_schedule_score(self, job: Dict) -> tuple[int, List[str]]:
        """
        Calculate schedule compatibility score (0-100)
        Returns (score, list of reasons)
        """
        score = 50  # Start neutral
        reasons = []

        description = (job.get('description', '') + ' ' +
                      job.get('schedule_notes', '')).lower()

        # Positive indicators
        if any(word in description for word in ['flexible', 'remote', 'hybrid', 'work from home']):
            score += 20
            reasons.append("✓ Flexible/remote work options mentioned")

        if any(phrase in description for phrase in ['business hours', 'day shift', 'monday-friday', 'm-f']):
            score += 15
            reasons.append("✓ Standard business hours (compatible with custody)")

        if 'predictable' in description or 'structured' in description:
            score += 10
            reasons.append("✓ Predictable schedule mentioned")

        # Negative indicators
        if any(word in description for word in ['rotating', 'on-call', '24/7', 'shift work']):
            score -= 20
            reasons.append("⚠ Rotating schedule or on-call requirements")

        if any(phrase in description for phrase in ['night shift', 'evening', 'overnight']):
            score -= 25
            reasons.append("⚠ Night/evening work may conflict with custody")

        if 'weekend' in description and 'required' in description:
            score -= 15
            reasons.append("⚠ Weekend work may limit availability during custody-free time")

        # Cap score at reasonable bounds
        score = max(0, min(100, score))

        return score, reasons

    def calculate_environment_score(self, job: Dict) -> tuple[int, List[str]]:
        """
        Calculate work environment compatibility score (0-100)
        Returns (score, list of reasons)
        """
        score = 50
        reasons = []

        description = job.get('description', '').lower()
        company = job.get('company', '').lower()

        # Positive indicators for ADHD-friendly, consistent environments
        if any(word in description for word in ['structured', 'established', 'clear process', 'documented']):
            score += 15
            reasons.append("✓ Structured environment with clear processes")

        if any(word in description for word in ['quality', 'lean', 'six sigma', 'continuous improvement']):
            score += 10
            reasons.append("✓ Process-oriented culture (consistency valued)")

        if 'federal' in company or 'government' in description:
            score += 15
            reasons.append("✓ Government/federal position (typically structured policies)")

        if any(word in description for word in ['problem solving', 'analytical', 'improvement']):
            score += 10
            reasons.append("✓ Problem-solving skills valued")

        # Check for large, established companies (tend to have consistent policies)
        established_companies = ['whirlpool', 'cook group', 'salesforce', 'lippert', 'health']
        if any(comp in company for comp in established_companies):
            score += 10
            reasons.append("✓ Established company with likely consistent policies")

        # Negative indicators
        if any(word in description for word in ['fast-paced', 'rapidly changing', 'startup', 'dynamic']):
            score -= 15
            reasons.append("⚠ Fast-paced/rapidly changing environment mentioned")

        if 'startup' in description or 'rapidly growing' in description:
            score -= 10
            reasons.append("⚠ Startup/high-growth environment (may lack consistency)")

        score = max(0, min(100, score))

        return score, reasons

    def calculate_skills_match(self, job: Dict) -> tuple[int, List[str]]:
        """
        Calculate skills match score (0-100)
        Returns (score, list of matched skills)
        """
        description = job.get('description', '').lower()
        title = job.get('title', '').lower()

        matched_skills = []
        skill_keywords = {
            'LEAN Manufacturing': ['lean', 'continuous improvement', 'kaizen', '5s'],
            'Quality Assurance': ['quality', 'qa', 'qc', 'iso', 'compliance'],
            'Operations Management': ['operations', 'production', 'manufacturing', 'facilities'],
            'Customer Service': ['customer', 'client', 'service', 'relationship'],
            'Problem Solving': ['problem solving', 'analytical', 'troubleshoot', 'root cause'],
            'Team Leadership': ['leadership', 'management', 'supervisor', 'team lead'],
            'Hospitality': ['hospitality', 'hotel', 'casino', 'guest services'],
            'Business Education': ['business', 'mba', 'bachelor', 'degree']
        }

        for skill, keywords in skill_keywords.items():
            if any(keyword in description or keyword in title for keyword in keywords):
                matched_skills.append(skill)

        # Calculate score based on matches
        match_percentage = (len(matched_skills) / len(skill_keywords)) * 100
        score = min(100, match_percentage * 1.2)  # Slight boost for good matches

        return int(score), matched_skills

    def analyze_job(self, job: Dict) -> Dict:
        """Perform complete analysis on a job listing"""
        schedule_score, schedule_reasons = self.calculate_schedule_score(job)
        environment_score, environment_reasons = self.calculate_environment_score(job)
        skills_score, matched_skills = self.calculate_skills_match(job)

        # Calculate overall compatibility score
        overall_score = int(
            schedule_score * 0.35 +  # Schedule is critical
            environment_score * 0.35 +  # Environment fit is critical
            skills_score * 0.30  # Skills are important but somewhat flexible
        )

        # Determine recommendation level
        if overall_score >= 75:
            recommendation = "HIGHLY RECOMMENDED"
        elif overall_score >= 60:
            recommendation = "RECOMMENDED"
        elif overall_score >= 45:
            recommendation = "CONSIDER WITH CAUTION"
        else:
            recommendation = "NOT RECOMMENDED"

        return {
            'job': job,
            'scores': {
                'overall': overall_score,
                'schedule': schedule_score,
                'environment': environment_score,
                'skills': skills_score
            },
            'schedule_analysis': schedule_reasons,
            'environment_analysis': environment_reasons,
            'matched_skills': matched_skills,
            'recommendation': recommendation
        }


class FutureOpportunityPredictor:
    """Predict future job opportunities based on industry trends"""

    def __init__(self, config: JobFinderConfig):
        self.config = config

    def get_industry_insights(self) -> List[Dict]:
        """Get insights about industries and companies in the area"""
        return [
            {
                'industry': 'Manufacturing',
                'trend': 'Growing',
                'companies': ['Whirlpool', 'Cook Group', 'Lippert Components', 'Applied Innovation'],
                'typical_roles': [
                    'Operations Manager',
                    'Quality Manager',
                    'Process Improvement Specialist',
                    'Supply Chain Manager'
                ],
                'salary_range': '$65,000 - $95,000',
                'insights': 'Southwest Michigan has strong manufacturing presence with focus on LEAN methodologies. Many companies seeking operations and quality professionals.',
                'schedule_compatibility': 'High - Most roles are day shift with standard business hours'
            },
            {
                'industry': 'Healthcare',
                'trend': 'Stable/Growing',
                'companies': ['Lakeland Health', 'Spectrum Health', 'Various medical practices'],
                'typical_roles': [
                    'Healthcare Operations Manager',
                    'Quality/Compliance Manager',
                    'Practice Manager',
                    'Facilities Manager'
                ],
                'salary_range': '$68,000 - $95,000',
                'insights': 'Healthcare sector offers operations and quality roles with structured environments. May require some on-call but many admin roles are M-F.',
                'schedule_compatibility': 'Medium-High - Administrative roles typically M-F'
            },
            {
                'industry': 'Food & Beverage',
                'trend': 'Growing',
                'companies': ['Various wineries', 'Craft breweries', 'Food processing plants'],
                'typical_roles': [
                    'Operations Manager',
                    'Quality Assurance Manager',
                    'Production Manager'
                ],
                'salary_range': '$60,000 - $85,000',
                'insights': 'Harbor Country has growing wine/brewery industry. Quality and operations roles combine manufacturing and hospitality experience.',
                'schedule_compatibility': 'Medium - Some weekend/evening work may be required'
            },
            {
                'industry': 'Remote Corporate Roles',
                'trend': 'Growing',
                'companies': ['Salesforce', 'Various tech companies', 'National corporations'],
                'typical_roles': [
                    'Customer Success Manager',
                    'Operations Specialist',
                    'Business Analyst',
                    'Project Manager'
                ],
                'salary_range': '$75,000 - $110,000',
                'insights': 'Remote work explosion means many corporate roles accessible from Sawyer area. Companies increasingly value LEAN/operations experience for remote ops roles.',
                'schedule_compatibility': 'High - Most offer flexible schedules within business hours'
            },
            {
                'industry': 'Education/Training',
                'trend': 'Stable',
                'companies': ['Lake Michigan College', 'Corporate training departments', 'Consulting firms'],
                'typical_roles': [
                    'Training Manager',
                    'Organizational Development Specialist',
                    'LEAN/Quality Consultant'
                ],
                'salary_range': '$55,000 - $85,000',
                'insights': 'Manufacturing experience translates well to training roles. Many companies need training managers for operations and quality programs.',
                'schedule_compatibility': 'High - Typically standard business hours'
            },
            {
                'industry': 'Hospitality Management',
                'trend': 'Seasonal/Stable',
                'companies': ['Harbor Grand', 'Various resorts', 'Four Winds Casino', 'Conference centers'],
                'typical_roles': [
                    'General Manager',
                    'Operations Manager',
                    'Guest Services Manager'
                ],
                'salary_range': '$50,000 - $80,000',
                'insights': 'Direct hospitality management experience applicable but schedule requirements often conflict with custody needs. Consider corporate hospitality roles instead.',
                'schedule_compatibility': 'Low - Typically requires nights, weekends, holidays'
            }
        ]

    def get_emerging_opportunities(self) -> List[str]:
        """Get list of emerging opportunity trends"""
        return [
            "🔮 Supply Chain Resilience: Companies investing heavily in supply chain management roles (your LEAN/operations background is valuable here)",
            "🔮 Quality 4.0: Integration of digital tools with quality management - traditional QA experience + willingness to learn tech tools",
            "🔮 Remote Operations Roles: National companies hiring remote operations managers, customer success, and business operations roles",
            "🔮 Healthcare Operations: Aging population driving healthcare expansion in Southwest Michigan",
            "🔮 Sustainable Manufacturing: Growing focus on sustainable practices in manufacturing (LEAN principles align well)",
            "🔮 Consulting Opportunities: Your combined manufacturing + hospitality experience positions you well for operational consulting"
        ]


class JobReporter:
    """Generate formatted reports of job findings"""

    def __init__(self):
        pass

    def print_job_analysis(self, analysis: Dict):
        """Print detailed analysis of a single job"""
        job = analysis['job']
        scores = analysis['scores']

        print("\n" + "="*80)
        print(f"🎯 {job['title']}")
        print(f"🏢 {job['company']}")
        print(f"📍 {job['location']}")
        print(f"💰 ${job['salary_min']:,} - ${job['salary_max']:,}" if job['salary_max'] > 0 else f"💰 ${job['salary_min']:,}+")
        print(f"📅 Posted: {job.get('posted_date', 'N/A')[:10]}")
        print(f"🔗 {job.get('url', 'N/A')}")
        print(f"\n⭐ OVERALL SCORE: {scores['overall']}/100 - {analysis['recommendation']}")
        print(f"   • Schedule Compatibility: {scores['schedule']}/100")
        print(f"   • Environment Fit: {scores['environment']}/100")
        print(f"   • Skills Match: {scores['skills']}/100")

        if analysis['schedule_analysis']:
            print(f"\n📅 SCHEDULE ANALYSIS:")
            for reason in analysis['schedule_analysis']:
                print(f"   {reason}")

        if analysis['environment_analysis']:
            print(f"\n🏢 WORK ENVIRONMENT:")
            for reason in analysis['environment_analysis']:
                print(f"   {reason}")

        if analysis['matched_skills']:
            print(f"\n✅ MATCHED SKILLS:")
            for skill in analysis['matched_skills']:
                print(f"   • {skill}")

        print("\n📝 DESCRIPTION PREVIEW:")
        desc = job.get('description', 'No description available')
        preview = desc[:300] + "..." if len(desc) > 300 else desc
        print(f"   {preview}")

        if job.get('warning'):
            print(f"\n⚠️  WARNING: {job['warning']}")

    def print_summary_report(self, analyses: List[Dict], config: JobFinderConfig):
        """Print summary report of all findings"""
        print("\n" + "="*80)
        print("📊 JOB SEARCH SUMMARY")
        print("="*80)
        print(f"Location: Within {config.radius_miles} miles of {config.location}")
        print(f"Salary Range: ${config.min_salary:,} - ${config.max_salary:,}+")
        print(f"Total Jobs Found: {len(analyses)}")

        # Count by recommendation level
        highly_rec = sum(1 for a in analyses if a['recommendation'] == 'HIGHLY RECOMMENDED')
        recommended = sum(1 for a in analyses if a['recommendation'] == 'RECOMMENDED')
        consider = sum(1 for a in analyses if a['recommendation'] == 'CONSIDER WITH CAUTION')
        not_rec = sum(1 for a in analyses if a['recommendation'] == 'NOT RECOMMENDED')

        print(f"\n📈 BREAKDOWN:")
        print(f"   🌟 Highly Recommended: {highly_rec}")
        print(f"   ✅ Recommended: {recommended}")
        print(f"   ⚠️  Consider with Caution: {consider}")
        print(f"   ❌ Not Recommended: {not_rec}")

    def print_industry_insights(self, predictor: FutureOpportunityPredictor):
        """Print future opportunity predictions"""
        print("\n" + "="*80)
        print("🔮 INDUSTRY INSIGHTS & FUTURE OPPORTUNITIES")
        print("="*80)

        insights = predictor.get_industry_insights()

        for insight in insights:
            print(f"\n📊 {insight['industry'].upper()} - {insight['trend']}")
            print(f"   Salary Range: {insight['salary_range']}")
            print(f"   Schedule Compatibility: {insight['schedule_compatibility']}")
            print(f"\n   Key Companies:")
            for company in insight['companies'][:3]:
                print(f"      • {company}")
            print(f"\n   Typical Roles:")
            for role in insight['typical_roles'][:3]:
                print(f"      • {role}")
            print(f"\n   💡 {insight['insights']}")

        print("\n" + "-"*80)
        print("🌟 EMERGING OPPORTUNITIES TO WATCH:")
        print("-"*80)

        for opportunity in predictor.get_emerging_opportunities():
            print(f"\n{opportunity}")

    def export_to_json(self, analyses: List[Dict], filename: str = "job_search_results.json"):
        """Export results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(analyses, indent=2, fp=f, default=str)
        print(f"\n✅ Results exported to {filename}")


def main():
    """Main execution function"""
    print("="*80)
    print("🔍 JOB FINDER - Sawyer, MI Area")
    print("   Specialized Search for Custody-Friendly Positions")
    print("="*80)

    # Load configuration
    config = JobFinderConfig()
    print(f"\n⚙️  Configuration loaded from {config.config_file}")
    print(f"   Location: {config.location} ({config.radius_miles} mile radius)")
    print(f"   Salary: ${config.min_salary:,} - ${config.max_salary:,}+")

    # Initialize components
    searcher = JobSearcher(config)
    analyzer = JobAnalyzer(config)
    predictor = FutureOpportunityPredictor(config)
    reporter = JobReporter()

    # Search for jobs
    print("\n🔎 Searching for job opportunities...")
    jobs = searcher.search_all_sources()

    if not jobs:
        print("\n❌ No jobs found. Please check API configuration or try again later.")
        return

    print(f"✅ Found {len(jobs)} total positions")

    # Analyze all jobs
    print("\n🔬 Analyzing jobs for compatibility...")
    analyses = []
    for job in jobs:
        analysis = analyzer.analyze_job(job)
        analyses.append(analysis)

    # Sort by overall score
    analyses.sort(key=lambda x: x['scores']['overall'], reverse=True)

    # Print summary
    reporter.print_summary_report(analyses, config)

    # Print top recommendations
    print("\n" + "="*80)
    print("🌟 TOP RECOMMENDATIONS")
    print("="*80)

    top_jobs = [a for a in analyses if a['scores']['overall'] >= 60]
    if top_jobs:
        for analysis in top_jobs[:5]:  # Show top 5
            reporter.print_job_analysis(analysis)
    else:
        print("\nNo positions meet the recommended threshold.")
        print("Showing best available options:\n")
        for analysis in analyses[:3]:  # Show top 3 regardless
            reporter.print_job_analysis(analysis)

    # Print industry insights
    reporter.print_industry_insights(predictor)

    # Export results
    reporter.export_to_json(analyses)

    print("\n" + "="*80)
    print("✅ JOB SEARCH COMPLETE")
    print("="*80)
    print("\n💡 NEXT STEPS:")
    print("   1. Review the top recommendations above")
    print("   2. Visit company websites to check for additional unlisted positions")
    print("   3. Consider reaching out to companies directly about future opportunities")
    print("   4. Set up job alerts on company career pages")
    print("   5. Network with professionals in target industries (LinkedIn)")
    print("   6. Review job_search_results.json for complete details")
    print("\n📝 TO CUSTOMIZE: Edit job_finder_config.json and run again")
    print()


if __name__ == "__main__":
    main()
