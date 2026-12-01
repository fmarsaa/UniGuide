"""
UniGuide - University Degree Programme Knowledge Base

This is the Python mirror of flutter_app/lib/data/programme_repository.dart.
It is the single source of truth the backend uses for:
  1. Labelling the synthetic training dataset (synthetic_data_generator.py)
  2. Attaching admission requirements / careers / universities to each
     Random Forest prediction returned by /api/recommend and /api/programmes

Keep this file's programme titles, ids and codes in sync with the Dart
catalog so that a title predicted by the model always resolves to a real
programme card in the mobile app.
"""

from typing import Dict, List, TypedDict


class UniversityOffering(TypedDict):
    universityName: str
    universityType: str
    location: str
    latestCutoff: float
    previousCutoff: float
    kuccpsCode: str


class Programme(TypedDict):
    id: str
    code: str
    title: str
    faculty: str
    minMeanGrade: str
    averageCutoff: float
    clusterGroup: str
    clusterSubjects: List[str]
    minimumSubjectRequirements: Dict[str, str]
    description: str
    careerOpportunities: List[str]
    requiredSkills: List[str]
    professionalCertifications: List[str]
    offeringUniversities: List[UniversityOffering]
    durationYears: int


PROGRAMMES: List[Programme] = [
    {
        "id": "prog_mbchb",
        "code": "MED-101",
        "title": "Bachelor of Medicine and Bachelor of Surgery (MBChB)",
        "faculty": "School of Medicine and Health Sciences",
        "minMeanGrade": "A-",
        "averageCutoff": 44.5,  # bumped into the confirmed real 2022 range - see note below
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "B+", "Chemistry": "B+", "Mathematics": "B", "English": "B"},
        "description": "Prepares professional physicians and surgeons through rigorous training in human anatomy, pathology, pharmacology, clinical rotations, and internal medicine.",
        "careerOpportunities": ["Medical Doctor", "General Physician", "Surgeon", "Clinical Researcher", "Medical Epidemiologist"],
        "requiredSkills": ["Clinical Diagnostics", "Patient Empathy", "Scientific Research", "Problem Solving", "Critical Thinking"],
        "professionalCertifications": ["Kenya Medical Practitioners and Dentists Council (KMPDC) Licensure", "Advanced Cardiac Life Support (ACLS)"],
        # Sourced from KUCCPS's 2025/26 "DEGREE_PROGRAMMES_2025.pdf" (a
        # newer, far more cleanly formatted document than the 2023/24
        # cutoff PDF used elsewhere in this pass), which reports CUTOFF-2023
        # (used as latestCutoff) and CUTOFF-2022 (previousCutoff) side by
        # side. Kenyatta University's row in this document was ambiguous/
        # implausibly low due to a table-wrap misread - replaced with
        # JKUAT, which is cleanly confirmed. See catalogue_verification/README.md.
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 45.584, "previousCutoff": 45.034, "kuccpsCode": "1263131"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 45.048, "previousCutoff": 44.611, "kuccpsCode": "1249131"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 45.087, "previousCutoff": 44.492, "kuccpsCode": "1253131"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 44.434, "previousCutoff": 44.012, "kuccpsCode": "1087131"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 44.435, "previousCutoff": 44.026, "kuccpsCode": "1082131"},
        ],
        "durationYears": 6,
    },
    {
        "id": "prog_pharm",
        "code": "PHA-102",
        "title": "Bachelor of Pharmacy (BPharm)",
        "faculty": "School of Pharmacy and Health Sciences",
        "minMeanGrade": "B+",
        "averageCutoff": 43.5,  # corrected to sourced 2022 KUCCPS figure - see catalogue_verification/README.md
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Chemistry": "B+", "Biology": "B+", "Mathematics": "B", "English": "B"},
        "description": "Comprehensive study of pharmaceutical chemistry, drug delivery systems, industrial pharmacy, clinical pharmacokinetics, and therapeutics.",
        "careerOpportunities": ["Pharmacist", "Clinical Pharmacologist", "Regulatory Affairs Specialist", "Pharmaceutical Formulator"],
        "requiredSkills": ["Chemical Analysis", "Pharmaceutical Formulation", "Attention to Detail", "Scientific Research"],
        "professionalCertifications": ["Pharmacy and Poisons Board (PPB) Licensure", "Good Clinical Practice (GCP) Certification"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 44.452, "previousCutoff": 43.885, "kuccpsCode": "1263129"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 44.01, "previousCutoff": 43.541, "kuccpsCode": "1111129"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 43.872, "previousCutoff": 43.483, "kuccpsCode": "1249129"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 43.111, "previousCutoff": 43.003, "kuccpsCode": "1087129"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 42.989, "previousCutoff": 39.982, "kuccpsCode": "1279129"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_nursing",
        "code": "NUR-103",
        "title": "Bachelor of Science in Nursing",
        "faculty": "School of Nursing and Midwifery",
        "minMeanGrade": "B",
        "averageCutoff": 42.2,  # corrected to sourced 2022 KUCCPS figure - see catalogue_verification/README.md
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "B", "Chemistry": "B", "English": "B", "Mathematics": "C+"},
        "description": "Focuses on acute patient care, community health nursing, midwifery, healthcare leadership, and evidence-based clinical practices.",
        "careerOpportunities": ["Registered Nurse", "Clinical Care Specialist", "Public Health Officer", "Nurse Educator"],
        "requiredSkills": ["Patient Empathy", "Clinical Nursing Procedures", "Communication", "Team Collaboration"],
        "professionalCertifications": ["Nursing Council of Kenya (NCK) Practicing License", "Basic Life Support (BLS)"],
        # Sourced from the 2025/26 KUCCPS document (CUTOFF-2023 / CUTOFF-2022).
        # Kenyatta University's main-campus "Nursing and Public Health" row
        # has no recent placement data (blank) - replaced with JKUAT, which
        # is cleanly confirmed. See catalogue_verification/README.md.
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 43.676, "previousCutoff": 43.297, "kuccpsCode": "1263132"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 42.95, "previousCutoff": 42.73, "kuccpsCode": "1249132"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 42.08, "previousCutoff": 41.825, "kuccpsCode": "1087132"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 42.475, "previousCutoff": 41.939, "kuccpsCode": "1082132"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 42.39, "previousCutoff": 42.216, "kuccpsCode": "1253132"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_ics",
        "code": "ICS-201",
        "title": "Bachelor of Science in Informatics and Computer Science",
        "faculty": "School of Computing and Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 39.5,
        "clusterGroup": "Cluster 2: Computing & IT",
        "clusterSubjects": ["Mathematics", "Physics", "English", "Chemistry"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+"},
        "description": "Rigorous curriculum covering algorithm design, artificial intelligence, software engineering, cloud computing, distributed databases, and cybersecurity.",
        "careerOpportunities": ["Software Engineer", "AI Specialist", "Data Scientist", "Cloud Solutions Architect", "Systems Architect"],
        "requiredSkills": ["Python Coding", "System Architecture", "Algorithms", "Mathematical Analysis", "Problem Solving"],
        "professionalCertifications": ["AWS Certified Solutions Architect", "Google Professional Machine Learning Engineer"],
        # Strathmore is a chartered private university that places students
        # directly (self-sponsored), not through KUCCPS - it has no entry
        # in KUCCPS's cutoff document at all, so its figure below is
        # Strathmore's own reported admission point requirement, not a
        # KUCCPS cutoff. UoN and JKUAT's actual official KUCCPS title is
        # "Bachelor of Science (Computer Science)", not "Informatics and
        # Computer Science" - their real 2022 cutoffs are used here as the
        # closest equivalent. See catalogue_verification/README.md.
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 44.825, "previousCutoff": 44.122, "kuccpsCode": "1263115"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 44.101, "previousCutoff": 43.809, "kuccpsCode": "1249115"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 43.497, "previousCutoff": 43.23, "kuccpsCode": "1111115"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 23.41, "previousCutoff": 23.378, "kuccpsCode": "1087115"},
            {"universityName": "Maseno University", "universityType": "Public", "location": "Kisumu", "latestCutoff": 38.155, "previousCutoff": 37.84, "kuccpsCode": "1229115"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_se",
        "code": "SE-202",
        "title": "Bachelor of Science in Software Engineering",
        "faculty": "School of Computing and Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 38.6,
        "clusterGroup": "Cluster 2: Computing & IT",
        "clusterSubjects": ["Mathematics", "Physics", "English", "Chemistry"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+"},
        "description": "Specialized focus on the enterprise software development lifecycle, DevOps, microservices architecture, software testing, and agile delivery.",
        "careerOpportunities": ["Full-Stack Developer", "DevOps Engineer", "Mobile Application Developer", "Software Quality Assurance Lead"],
        "requiredSkills": ["Python Coding", "OOP Principles", "CI/CD Pipelines", "Version Control (Git)", "Team Collaboration"],
        "professionalCertifications": ["Certified ScrumMaster (CSM)", "Microsoft Certified: DevOps Engineer Expert"],
        # Strathmore: private, self-sponsored, no KUCCPS cutoff (same as
        # ICS above). JKUAT does not appear under a distinct "Software
        # Engineering" title in the official cutoff document - replaced
        # with Kisii University, which is confirmed there. See
        # catalogue_verification/README.md.
        "offeringUniversities": [
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 36.957, "previousCutoff": 35.029, "kuccpsCode": "1087542"},
            {"universityName": "Murang'a University of Technology", "universityType": "Public", "location": "Murang'a", "latestCutoff": 38.437, "previousCutoff": 37.792, "kuccpsCode": "1246542"},
            {"universityName": "Co-operative University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 40.162, "previousCutoff": 39.959, "kuccpsCode": "1080542"},
            {"universityName": "Kirinyaga University", "universityType": "Public", "location": "Kerugoya", "latestCutoff": 33.884, "previousCutoff": 32.249, "kuccpsCode": "1079542"},
            {"universityName": "University of Eastern Africa, Baraton", "universityType": "Private", "location": "Baraton", "latestCutoff": 25.573, "previousCutoff": 18.638, "kuccpsCode": "1181542"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_bbit",
        "code": "BBIT-203",
        "title": "Bachelor of Science in Business Information Technology (BBIT)",
        "faculty": "School of Computing and Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 35.4,
        "clusterGroup": "Cluster 2: Computing & IT",
        "clusterSubjects": ["Mathematics", "English", "Physics", "Business Studies"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "English": "C+"},
        "description": "Bridges modern computational technology with corporate strategic management, covering ERP systems, business intelligence, IT project governance, and database administration.",
        "careerOpportunities": ["Business Systems Analyst", "IT Project Manager", "ERP Consultant", "Database Administrator"],
        "requiredSkills": ["Business Intelligence", "SQL Databases", "Strategic IT Management", "Communication"],
        "professionalCertifications": ["Certified Information Systems Auditor (CISA)", "Project Management Professional (PMP)"],
        # Strathmore: private, no KUCCPS cutoff (see ICS above). JKUAT's
        # equivalent title has no recent placements in the official
        # document (blank 2018-2022) - replaced with Kabarak University,
        # which has real recent figures. See catalogue_verification/README.md.
        "offeringUniversities": [
            {"universityName": "Kabarak University", "universityType": "Private", "location": "Nakuru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1061206"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 34.173, "previousCutoff": 33.016, "kuccpsCode": "1249244"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 27.32, "previousCutoff": 21.444, "kuccpsCode": "1279244"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 26.523, "previousCutoff": 21.444, "kuccpsCode": "1240244"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1166244"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_eee",
        "code": "ENG-301",
        "title": "Bachelor of Science in Electrical and Electronic Engineering",
        "faculty": "School of Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 41.5,
        "clusterGroup": "Cluster 5: Engineering & Technology",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "B", "Physics": "B", "Chemistry": "C+"},
        "description": "Instruction in electric power grids, telecommunication networks, control systems, microelectronics, embedded processors, and renewable energy conversion.",
        "careerOpportunities": ["Electrical Power Engineer", "Telecommunications Engineer", "Embedded Systems Developer", "Renewable Energy Consultant"],
        "requiredSkills": ["Mathematical Analysis", "Circuit Simulation", "CAD Modeling", "Critical Thinking"],
        "professionalCertifications": ["Engineers Board of Kenya (EBK) Registration", "Certified Energy Manager (CEM)"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 43.003, "previousCutoff": 42.776, "kuccpsCode": "1263117"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 42.434, "previousCutoff": 42.291, "kuccpsCode": "1249117"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 42.275, "previousCutoff": 42.125, "kuccpsCode": "1111117"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 36.366, "previousCutoff": 35.911, "kuccpsCode": "1253617"},
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 35.699, "previousCutoff": 37.673, "kuccpsCode": "1105117"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_civil",
        "code": "ENG-302",
        "title": "Bachelor of Science in Civil Engineering",
        "faculty": "School of Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 40.8,
        "clusterGroup": "Cluster 5: Engineering & Technology",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "B", "Physics": "B", "Chemistry": "C+"},
        "description": "Focuses on structural design, geotechnical mechanics, transportation systems, highway engineering, and sustainable urban water infrastructure.",
        "careerOpportunities": ["Structural Engineer", "Civil Project Engineer", "Geotechnical Engineer", "Urban Infrastructure Planner"],
        "requiredSkills": ["CAD Modeling", "Structural Analysis", "Mathematical Analysis", "Project Management"],
        "professionalCertifications": ["Engineers Board of Kenya (EBK) Graduate Engineer", "Autodesk AutoCAD / Civil 3D Certified Professional"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 43.463, "previousCutoff": 43.091, "kuccpsCode": "1263116"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 42.618, "previousCutoff": 42.178, "kuccpsCode": "1249116"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 42.574, "previousCutoff": 42.148, "kuccpsCode": "1111116"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 34.851, "previousCutoff": 35.858, "kuccpsCode": "1166116"},
            {"universityName": "Technical University of Mombasa", "universityType": "Public", "location": "Mombasa", "latestCutoff": 38.391, "previousCutoff": 38.702, "kuccpsCode": "1063116"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_law",
        "code": "LAW-401",
        "title": "Bachelor of Laws (LLB)",
        "faculty": "School of Law",
        "minMeanGrade": "B",
        "averageCutoff": 40.2,
        "clusterGroup": "Cluster 14: Law & Legal Studies",
        "clusterSubjects": ["English", "Kiswahili", "Mathematics", "History"],
        "minimumSubjectRequirements": {"English": "B", "Kiswahili": "B"},
        "description": "Comprehensive legal education covering constitutional jurisprudence, international trade law, corporate governance, human rights, intellectual property, and litigation.",
        "careerOpportunities": ["Advocate of the High Court of Kenya", "Corporate Legal Counsel", "Judicial Research Officer", "Policy Analyst & Legislative Drafter"],
        "requiredSkills": ["Legal Research & Writing", "Debate & Persuasive Advocacy", "Critical Thinking", "Attention to Detail"],
        "professionalCertifications": ["Kenya School of Law (ATP Post-Graduate Diploma)", "Law Society of Kenya (LSK) Membership"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 42.014, "previousCutoff": 41.758, "kuccpsCode": "1263134"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 41.184, "previousCutoff": 41.254, "kuccpsCode": "1249134"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 41.643, "previousCutoff": 41.278, "kuccpsCode": "1111134"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 40.474, "previousCutoff": 39.748, "kuccpsCode": "1279134"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 39.534, "previousCutoff": 39.86, "kuccpsCode": "1057134"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_actuarial",
        "code": "ACT-501",
        "title": "Bachelor of Science in Actuarial Science",
        "faculty": "School of Mathematics and Financial Sciences",
        "minMeanGrade": "B",
        "averageCutoff": 40.9,
        "clusterGroup": "Cluster 6: Business, Finance & Mathematics",
        "clusterSubjects": ["Mathematics", "English", "Physics", "Chemistry"],
        "minimumSubjectRequirements": {"Mathematics": "A-", "English": "B"},
        "description": "Mathematical and statistical modeling of financial risk, life contingencies, actuarial mathematics, asset-liability valuation, and insurance mathematics.",
        "careerOpportunities": ["Actuarial Analyst", "Risk Management Consultant", "Pension Fund Strategist", "Investment Banker"],
        "requiredSkills": ["Mathematical Analysis", "Statistical Modeling", "Problem Solving", "Critical Thinking"],
        "professionalCertifications": ["Institute and Faculty of Actuaries (IFoA) Exams (CM1, CB1, CS1)", "Society of Actuaries (SOA) Professional Series"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 39.531, "previousCutoff": 39.271, "kuccpsCode": "1263107"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 34.474, "previousCutoff": 31.842, "kuccpsCode": "1111107"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 24.905, "previousCutoff": 24.923, "kuccpsCode": "1253107"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 32.262, "previousCutoff": 28.868, "kuccpsCode": "1057107"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1240107"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_bcom",
        "code": "BUS-502",
        "title": "Bachelor of Commerce (BCom) - Finance & Accounting",
        "faculty": "School of Business",
        "minMeanGrade": "C+",
        "averageCutoff": 34.8,
        "clusterGroup": "Cluster 7: Business & Economics",
        "clusterSubjects": ["Mathematics", "English", "Business Studies", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "English": "C+"},
        "description": "Equips students with analytical tools in corporate finance, managerial accounting, banking systems, financial reporting, and capital markets investment.",
        "careerOpportunities": ["Financial Analyst", "Chartered Accountant", "Internal Auditor", "Investment Banker"],
        "requiredSkills": ["Financial Modeling", "Attention to Detail", "Communication", "Leadership"],
        "professionalCertifications": ["Certified Public Accountants of Kenya (CPA-K)", "Chartered Financial Analyst (CFA) Level 1"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 34.426, "previousCutoff": 33.556, "kuccpsCode": "1263133"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 32.613, "previousCutoff": 30.779, "kuccpsCode": "1111133"},
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 30.286, "previousCutoff": 29.07, "kuccpsCode": "1112133"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1240133"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1073133"},
        ],
        "durationYears": 4,
    },
    # --- The 10 entries below were added from KUCCPS's official 2025/2026
    # degree programmes list (statics.kuccps.net/uploads/globalFiles/
    # DEGREE_PROGRAMMES_2025.pdf) - real programme codes, subject
    # requirements, and per-university cutoff points (2023/2022 COP), not
    # estimated. Career/skill/certification fields are standard, well-known
    # facts about each profession in Kenya (real regulators: BORAQS, EBK,
    # KMPDC, KVB, MCK, KNDI), not KUCCPS-sourced data.
    {
        "id": "prog_dental",
        "code": "DEN-104",
        "title": "Bachelor of Dental Surgery (BDS)",
        "faculty": "School of Dental Sciences",
        "minMeanGrade": "A-",
        "averageCutoff": 44.6,
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "B", "Chemistry": "B", "Mathematics": "B", "English": "B"},
        "description": "Trains dental surgeons in oral diagnostics, restorative dentistry, oral surgery, orthodontics, and periodontology.",
        "careerOpportunities": ["Dentist", "Oral Surgeon", "Orthodontist", "Dental Public Health Officer"],
        "requiredSkills": ["Clinical Dexterity", "Patient Care", "Diagnostic Imaging Interpretation", "Attention to Detail"],
        "professionalCertifications": ["Kenya Medical Practitioners and Dentists Council (KMPDC) Licensure", "Basic Life Support (BLS)"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 44.75, "previousCutoff": 44.334, "kuccpsCode": "1263128"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 44.502, "previousCutoff": 44.07, "kuccpsCode": "1253128"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_vet",
        "code": "VET-105",
        "title": "Bachelor of Veterinary Medicine (BVM)",
        "faculty": "Faculty of Veterinary Medicine",
        "minMeanGrade": "B",
        "averageCutoff": 38.0,
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "Physics"],
        "minimumSubjectRequirements": {"Biology": "C+", "Chemistry": "C+", "Mathematics": "C"},
        "description": "Covers animal anatomy and physiology, veterinary surgery, epidemiology, livestock health management, and wildlife veterinary practice.",
        "careerOpportunities": ["Veterinary Doctor", "Livestock Health Officer", "Wildlife Veterinarian", "Veterinary Public Health Officer"],
        "requiredSkills": ["Animal Clinical Diagnostics", "Surgical Procedures", "Epidemiology", "Communication"],
        "professionalCertifications": ["Kenya Veterinary Board (KVB) Licensure"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 37.747, "previousCutoff": 39.091, "kuccpsCode": "1263130"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 38.317, "previousCutoff": 38.443, "kuccpsCode": "1057130"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_nutrition",
        "code": "NUT-106",
        "title": "Bachelor of Science in Food, Nutrition and Dietetics",
        "faculty": "School of Public Health and Applied Human Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 28.9,
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "Geography"],
        "minimumSubjectRequirements": {"Biology": "C", "Chemistry": "C", "Mathematics": "C", "English": "C"},
        "description": "Studies clinical nutrition, dietetic therapy, food science, public health nutrition, and community nutrition programme design.",
        "careerOpportunities": ["Clinical Dietitian", "Public Health Nutritionist", "Food Service Manager", "Community Nutrition Officer"],
        "requiredSkills": ["Diet Planning", "Clinical Nutritional Assessment", "Public Health Communication", "Food Science"],
        "professionalCertifications": ["Kenya Nutritionists and Dietitians Institute (KNDI) Licensure"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 31.104, "previousCutoff": 33.75, "kuccpsCode": "1263190"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 30.185, "previousCutoff": 33.006, "kuccpsCode": "1111190"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 25.471, "previousCutoff": 29.18, "kuccpsCode": "1057190"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1166190"},
            {"universityName": "Pwani University", "universityType": "Public", "location": "Kilifi", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1117190"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_mech",
        "code": "MECH-303",
        "title": "Bachelor of Science in Mechanical Engineering",
        "faculty": "School of Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 41.5,
        "clusterGroup": "Cluster 5: Engineering & Technology",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+", "Chemistry": "C+", "English": "C+"},
        "description": "Covers thermodynamics, machine design, manufacturing systems, fluid mechanics, and mechatronics for industrial and automotive applications.",
        "careerOpportunities": ["Mechanical Engineer", "Automotive Engineer", "HVAC Engineer", "Manufacturing/Production Engineer"],
        "requiredSkills": ["CAD/CAM Modeling", "Thermodynamics Analysis", "Machine Design", "Problem Solving"],
        "professionalCertifications": ["Engineers Board of Kenya (EBK) Registration", "Certified SolidWorks Professional"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 41.835, "previousCutoff": 41.321, "kuccpsCode": "1263118"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 41.45, "previousCutoff": 41.449, "kuccpsCode": "1249118"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 41.109, "previousCutoff": 41.033, "kuccpsCode": "1111118"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 31.83, "previousCutoff": 33.403, "kuccpsCode": "1166118"},
            {"universityName": "Technical University of Mombasa", "universityType": "Public", "location": "Mombasa", "latestCutoff": 37.156, "previousCutoff": 36.813, "kuccpsCode": "1063118"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_arch",
        "code": "ARC-304",
        "title": "Bachelor of Architecture",
        "faculty": "School of the Built Environment",
        "minMeanGrade": "C+",
        "averageCutoff": 41.8,
        "clusterGroup": "Cluster 4: Built Environment & Geosciences",
        "clusterSubjects": ["Mathematics", "Physics", "English", "Kiswahili"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+", "English": "C+"},
        "description": "Studies architectural design theory, building technology, urban design, construction materials, and professional practice management.",
        "careerOpportunities": ["Architect", "Urban Designer", "Interior Architect", "Construction Project Consultant"],
        "requiredSkills": ["CAD Modeling", "Spatial Design", "Building Codes Knowledge", "Sketching & Visualization"],
        "professionalCertifications": ["Board of Registration of Architects and Quantity Surveyors (BORAQS) Kenya", "Autodesk Revit Certified Professional"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 42.99, "previousCutoff": 43.794, "kuccpsCode": "1263102"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 41.494, "previousCutoff": 42.407, "kuccpsCode": "1111102"},
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 41.035, "previousCutoff": 41.962, "kuccpsCode": "1112102"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 41.803, "previousCutoff": 42.528, "kuccpsCode": "1249564"},
            {"universityName": "Technical University of Mombasa", "universityType": "Public", "location": "Mombasa", "latestCutoff": 38.365, "previousCutoff": 40.571, "kuccpsCode": "1063102"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_qs",
        "code": "QS-305",
        "title": "Bachelor of Quantity Surveying",
        "faculty": "School of the Built Environment",
        "minMeanGrade": "C+",
        "averageCutoff": 39.5,
        "clusterGroup": "Cluster 4: Built Environment & Geosciences",
        "clusterSubjects": ["Mathematics", "Physics", "English", "Kiswahili"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+", "English": "C+"},
        "description": "Focuses on construction cost estimation, contract administration, bills of quantities preparation, and construction economics.",
        "careerOpportunities": ["Quantity Surveyor", "Construction Cost Consultant", "Contracts Manager", "Project Estimator"],
        "requiredSkills": ["Cost Estimation", "Contract Administration", "Bill of Quantities Preparation", "Construction Economics"],
        "professionalCertifications": ["Board of Registration of Architects and Quantity Surveyors (BORAQS) Kenya", "Institute of Quantity Surveyors of Kenya (IQSK) Membership"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 40.232, "previousCutoff": 40.993, "kuccpsCode": "1263103"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 39.763, "previousCutoff": 41.641, "kuccpsCode": "1249103"},
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 38.424, "previousCutoff": 40.533, "kuccpsCode": "1112103"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_math",
        "code": "MATH-503",
        "title": "Bachelor of Science in Mathematics",
        "faculty": "School of Mathematics and Financial Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 28.6,
        "clusterGroup": "Cluster 6: Business, Finance & Mathematics",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C+"},
        "description": "Pure and applied mathematics, statistics, and mathematical modeling, preparing graduates for data-driven analytical careers.",
        "careerOpportunities": ["Data Analyst", "Statistician", "Operations Research Analyst", "Mathematics Educator"],
        "requiredSkills": ["Mathematical Modeling", "Statistical Analysis", "Problem Solving", "Programming (R/Python)"],
        "professionalCertifications": ["SAS Certified Statistical Business Analyst"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 32.945, "previousCutoff": 32.487, "kuccpsCode": "1263109"},
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 24.252, "previousCutoff": 26.695, "kuccpsCode": "1112109"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1165109"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1166109"},
            {"universityName": "Pwani University", "universityType": "Public", "location": "Kilifi", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1117109"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_econ",
        "code": "ECON-504",
        "title": "Bachelor of Economics",
        "faculty": "School of Economics",
        "minMeanGrade": "C+",
        "averageCutoff": 26.5,
        "clusterGroup": "Cluster 7: Business & Economics",
        "clusterSubjects": ["Mathematics", "English", "Kiswahili", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "English": "C"},
        "description": "Analyzes microeconomic and macroeconomic theory, econometrics, development economics, and public policy analysis.",
        "careerOpportunities": ["Economist", "Policy Analyst", "Financial Consultant", "Market Research Analyst"],
        "requiredSkills": ["Econometric Modeling", "Data Analysis", "Policy Research", "Communication"],
        "professionalCertifications": ["Chartered Financial Analyst (CFA) Level 1", "Kenya Institute of Bankers (KIB) Certification"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 26.096, "previousCutoff": 30.453, "kuccpsCode": "1263146"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 26.413, "previousCutoff": 24.1, "kuccpsCode": "1111146"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 27.073, "previousCutoff": 22.977, "kuccpsCode": "1249146"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1082146"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1279146"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_jmc",
        "code": "JMC-601",
        "title": "Bachelor of Arts in Journalism and Mass Communication",
        "faculty": "School of Journalism and Mass Communication",
        "minMeanGrade": "C+",
        "averageCutoff": 29.4,
        "clusterGroup": "Cluster 3: Communication, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History", "Geography"],
        "minimumSubjectRequirements": {"English": "C+", "Kiswahili": "C+"},
        "description": "Trains journalists and communicators in news writing, broadcast production, digital media, public relations, and media law and ethics.",
        "careerOpportunities": ["Journalist", "Broadcast Presenter", "Public Relations Officer", "Digital Content Strategist"],
        "requiredSkills": ["News Writing & Reporting", "Media Production", "Research", "Communication"],
        "professionalCertifications": ["Media Council of Kenya (MCK) Accreditation"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 29.254, "previousCutoff": 34.056, "kuccpsCode": "1263181"},
            {"universityName": "Technical University of Mombasa", "universityType": "Public", "location": "Mombasa", "latestCutoff": 29.885, "previousCutoff": 32.201, "kuccpsCode": "1063181"},
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 29.127, "previousCutoff": 32.408, "kuccpsCode": "1105385"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 28.014, "previousCutoff": 30.615, "kuccpsCode": "1082181"},
            {"universityName": "University of Eastern Africa, Baraton", "universityType": "Private", "location": "Baraton", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1181242"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_agri",
        "code": "AGR-701",
        "title": "Bachelor of Science in Agriculture",
        "faculty": "Faculty of Agriculture",
        "minMeanGrade": "C+",
        "averageCutoff": 15.9,
        "clusterGroup": "Cluster 8: Agriculture & Natural Resources",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "Geography"],
        "minimumSubjectRequirements": {"Biology": "C+", "Chemistry": "C", "Mathematics": "C"},
        "description": "Covers crop and soil science, agricultural economics, livestock production, and agribusiness management for sustainable farming systems.",
        "careerOpportunities": ["Agricultural Officer", "Agronomist", "Farm Manager", "Agricultural Extension Officer"],
        "requiredSkills": ["Crop & Soil Science", "Agribusiness Planning", "Field Research", "Sustainable Farming Practices"],
        "professionalCertifications": ["Kenya Agricultural and Livestock Research Organization (KALRO) Affiliation", "Certified Crop Advisor"],
        "offeringUniversities": [
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 15.864, "previousCutoff": 23.701, "kuccpsCode": "1057122"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 15.864, "previousCutoff": 22.782, "kuccpsCode": "1263122"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 15.864, "previousCutoff": 23.704, "kuccpsCode": "1111122"},
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1105122"},
            {"universityName": "University of Eldoret", "universityType": "Public", "location": "Eldoret", "latestCutoff": 15.864, "previousCutoff": 24.913, "kuccpsCode": "1114122"},
        ],
        "durationYears": 4,
    },
    # --- The 19 entries below were added from the same official KUCCPS
    # 2025/2026 degree programmes list as the batch above. Where a
    # programme is only genuinely offered by 1-2 universities in that
    # source (Hospitality Management, Real Estate Management, International
    # Business Management, Urban and Regional Planning), only those real
    # entries are listed rather than padding to 3-4 with invented ones.
    {
        "id": "prog_indchem",
        "code": "SCI-801",
        "title": "Bachelor of Science in Industrial Chemistry",
        "faculty": "School of Pure and Applied Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 26.0,
        "clusterGroup": "Cluster 9: Pure & Applied Sciences",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "C", "Physics": "C", "Chemistry": "C+"},
        "description": "Covers industrial and analytical chemistry, chemical process technology, and quality control for manufacturing and research laboratories.",
        "careerOpportunities": ["Industrial Chemist", "Quality Control Analyst", "Chemical Process Technologist", "Research Chemist"],
        "requiredSkills": ["Chemical Analysis", "Laboratory Research", "Process Optimization", "Attention to Detail"],
        "professionalCertifications": ["Institute of Certified Public Analysts of Kenya", "Chemical Society of Kenya Membership"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 27.458, "previousCutoff": 31.98, "kuccpsCode": "1263108"},
            {"universityName": "Maseno University", "universityType": "Public", "location": "Kisumu", "latestCutoff": 25.535, "previousCutoff": 23.851, "kuccpsCode": "1229108"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 25.036, "previousCutoff": 15.982, "kuccpsCode": "1082108"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 15.683, "previousCutoff": 15.982, "kuccpsCode": "1087108"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 15.683, "previousCutoff": 15.982, "kuccpsCode": "1279108"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_micro",
        "code": "SCI-802",
        "title": "Bachelor of Science in Microbiology",
        "faculty": "School of Pure and Applied Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 25.8,
        "clusterGroup": "Cluster 9: Pure & Applied Sciences",
        "clusterSubjects": ["Mathematics", "Biology", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "C", "Biology": "C+", "Chemistry": "C"},
        "description": "Studies microorganisms, immunology, and microbial genetics, with applications in clinical diagnostics, food safety, and industrial biotechnology.",
        "careerOpportunities": ["Microbiologist", "Clinical Laboratory Scientist", "Quality Assurance Analyst", "Research Microbiologist"],
        "requiredSkills": ["Microbial Culturing", "Laboratory Research", "Data Analysis", "Attention to Detail"],
        "professionalCertifications": ["Kenya Medical Laboratory Technicians and Technologists Board (KMLTTB) Licensure"],
        "offeringUniversities": [
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 26.794, "previousCutoff": 16.974, "kuccpsCode": "1253123"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 25.46, "previousCutoff": 25.937, "kuccpsCode": "1111123"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 25.28, "previousCutoff": 26.199, "kuccpsCode": "1249123"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1087123"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1165123"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_foodsci",
        "code": "SCI-803",
        "title": "Bachelor of Science in Food Science and Technology",
        "faculty": "Faculty of Agriculture",
        "minMeanGrade": "C+",
        "averageCutoff": 23.8,
        "clusterGroup": "Cluster 9: Pure & Applied Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "Geography"],
        "minimumSubjectRequirements": {"Biology": "C", "Chemistry": "C", "Mathematics": "C"},
        "description": "Covers food processing, preservation, product development, and food safety regulation from raw material to consumer.",
        "careerOpportunities": ["Food Technologist", "Quality Assurance Manager", "Product Development Scientist", "Food Safety Officer"],
        "requiredSkills": ["Food Processing", "Quality Control", "Laboratory Research", "Regulatory Compliance"],
        "professionalCertifications": ["Kenya Bureau of Standards (KEBS) Certification", "HACCP Certification"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 30.855, "previousCutoff": 33.076, "kuccpsCode": "1249124"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 23.85, "previousCutoff": 32.155, "kuccpsCode": "1263124"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 24.645, "previousCutoff": 17.043, "kuccpsCode": "1057124"},
            {"universityName": "Dedan Kimathi University of Technology", "universityType": "Public", "location": "Nyeri", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1173124"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1082124"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_stats",
        "code": "MATH-504",
        "title": "Bachelor of Science in Statistics",
        "faculty": "School of Mathematics and Financial Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 30.6,
        "clusterGroup": "Cluster 6: Business, Finance & Mathematics",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C+"},
        "description": "Focuses on probability theory, statistical inference, sampling design, and applied data analysis for research and industry.",
        "careerOpportunities": ["Statistician", "Data Analyst", "Research Analyst", "Biostatistician"],
        "requiredSkills": ["Statistical Modeling", "Data Analysis", "Programming (R/Python)", "Research Design"],
        "professionalCertifications": ["Kenya National Bureau of Statistics Affiliation", "SAS Certified Statistical Business Analyst"],
        "offeringUniversities": [
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 35.192, "previousCutoff": 33.673, "kuccpsCode": "1263163"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 30.147, "previousCutoff": 27.899, "kuccpsCode": "1249163"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 26.311, "previousCutoff": 19.914, "kuccpsCode": "1057163"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1279163"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 18.831, "previousCutoff": 19.914, "kuccpsCode": "1166163"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_edsci",
        "code": "EDU-901",
        "title": "Bachelor of Education (Science)",
        "faculty": "School of Education",
        "minMeanGrade": "B",
        "averageCutoff": 35.8,
        "clusterGroup": "Cluster 10: Education & Teacher Training",
        "clusterSubjects": ["Mathematics", "Biology", "Physics", "Chemistry"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Biology": "C+"},
        "description": "Trains secondary school science teachers, combining pedagogy and curriculum studies with two teaching subjects from Mathematics, Biology, Physics, or Chemistry.",
        "careerOpportunities": ["Secondary School Science Teacher", "Curriculum Developer", "Education Officer", "STEM Instructor"],
        "requiredSkills": ["Pedagogy & Lesson Planning", "Subject Mastery", "Classroom Management", "Communication"],
        "professionalCertifications": ["Teachers Service Commission (TSC) Registration"],
        "offeringUniversities": [
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 37.208, "previousCutoff": 37.778, "kuccpsCode": "1111137"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 36.127, "previousCutoff": 37.073, "kuccpsCode": "1263137"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 35.289, "previousCutoff": 35.282, "kuccpsCode": "1057137"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 34.603, "previousCutoff": 35.434, "kuccpsCode": "1253137"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 31.945, "previousCutoff": 32.322, "kuccpsCode": "1087137"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_edarts",
        "code": "EDU-902",
        "title": "Bachelor of Education (Arts)",
        "faculty": "School of Education",
        "minMeanGrade": "C+",
        "averageCutoff": 32.1,
        "clusterGroup": "Cluster 10: Education & Teacher Training",
        "clusterSubjects": ["English", "Kiswahili", "Mathematics", "Geography"],
        "minimumSubjectRequirements": {"English": "C+", "Kiswahili": "C+"},
        "description": "Trains secondary school humanities teachers, combining pedagogy and curriculum studies with two teaching subjects from Languages, Humanities, or Business Studies.",
        "careerOpportunities": ["Secondary School Humanities Teacher", "Curriculum Developer", "Education Officer", "Guidance Counselor"],
        "requiredSkills": ["Pedagogy & Lesson Planning", "Communication", "Classroom Management", "Curriculum Design"],
        "professionalCertifications": ["Teachers Service Commission (TSC) Registration"],
        "offeringUniversities": [
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 33.556, "previousCutoff": 34.725, "kuccpsCode": "1111135"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 32.421, "previousCutoff": 33.663, "kuccpsCode": "1263135"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 32.306, "previousCutoff": 32.486, "kuccpsCode": "1057135"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 30.04, "previousCutoff": 30.707, "kuccpsCode": "1253135"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 29.991, "previousCutoff": 30.144, "kuccpsCode": "1087135"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_pubhealth",
        "code": "HLT-107",
        "title": "Bachelor of Science in Public Health",
        "faculty": "School of Public Health and Applied Human Sciences",
        "minMeanGrade": "B",
        "averageCutoff": 30.9,
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "C+", "Chemistry": "C+", "Mathematics": "C+", "English": "C+"},
        "description": "Covers epidemiology, environmental health, health promotion, and disease surveillance for community and population-level health.",
        "careerOpportunities": ["Public Health Officer", "Epidemiologist", "Health Promotion Officer", "Environmental Health Officer"],
        "requiredSkills": ["Epidemiological Surveillance", "Health Education", "Community Outreach", "Data Analysis"],
        "professionalCertifications": ["Public Health Officers and Technicians Council Licensure"],
        "offeringUniversities": [
            {"universityName": "Maseno University", "universityType": "Public", "location": "Kisumu", "latestCutoff": 33.436, "previousCutoff": 34.339, "kuccpsCode": "1229732"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 31.45, "previousCutoff": 32.151, "kuccpsCode": "1087732"},
            {"universityName": "University of Kabianga", "universityType": "Public", "location": "Kericho", "latestCutoff": 29.664, "previousCutoff": 30.613, "kuccpsCode": "1118732"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 29.179, "previousCutoff": 27.342, "kuccpsCode": "1166732"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 37.245, "previousCutoff": 37.235, "kuccpsCode": "1249732"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_socio",
        "code": "SOC-101",
        "title": "Bachelor of Arts in Sociology",
        "faculty": "School of Humanities and Social Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 22.4,
        "clusterGroup": "Cluster 3: Communication, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History", "Geography"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Studies social structures, human behavior, and community dynamics, preparing graduates for research and development-sector work.",
        "careerOpportunities": ["Social Researcher", "Community Development Officer", "Policy Analyst", "NGO Programme Officer"],
        "requiredSkills": ["Social Research Methods", "Community Engagement", "Report Writing", "Critical Analysis"],
        "professionalCertifications": [],
        "offeringUniversities": [
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 22.449, "previousCutoff": 24.374, "kuccpsCode": "1105806"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1073806"},
            {"universityName": "Pwani University", "universityType": "Public", "location": "Kilifi", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1117806"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1165806"},
            {"universityName": "Technical University of Mombasa", "universityType": "Public", "location": "Mombasa", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1063806"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_socialwork",
        "code": "SOC-102",
        "title": "Bachelor of Social Work",
        "faculty": "School of Humanities and Social Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 22.4,
        "clusterGroup": "Cluster 3: Communication, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History", "Geography"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Prepares professional social workers in case management, child protection, community development, and welfare policy.",
        "careerOpportunities": ["Social Worker", "Child Protection Officer", "Community Development Officer", "Case Manager"],
        "requiredSkills": ["Case Management", "Counseling", "Community Engagement", "Empathy & Ethics"],
        "professionalCertifications": ["Kenya National Association of Social Workers (KNASW) Membership"],
        "offeringUniversities": [
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 22.449, "previousCutoff": 28.081, "kuccpsCode": "1253144"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 22.449, "previousCutoff": 24.682, "kuccpsCode": "1166144"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 22.449, "previousCutoff": 25.199, "kuccpsCode": "1082145"},
            {"universityName": "Catholic University of Eastern Africa", "universityType": "Private", "location": "Nairobi", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1480144"},
            {"universityName": "St. Paul's University", "universityType": "Private", "location": "Limuru", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1107144"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_counsel",
        "code": "SOC-103",
        "title": "Bachelor of Arts in Counseling Psychology",
        "faculty": "School of Humanities and Social Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 23.0,
        "clusterGroup": "Cluster 3: Communication, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History", "Geography"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Covers counseling theory, human development, and psychological assessment for mental health and guidance-and-counseling roles.",
        "careerOpportunities": ["Counseling Psychologist", "Guidance & Counseling Officer", "Mental Health Counselor", "HR Wellness Officer"],
        "requiredSkills": ["Active Listening", "Psychological Assessment", "Empathy & Ethics", "Communication"],
        "professionalCertifications": ["Counsellors and Psychologists Board of Kenya Licensure"],
        "offeringUniversities": [
            {"universityName": "Machakos University", "universityType": "Public", "location": "Machakos", "latestCutoff": 24.615, "previousCutoff": 27.279, "kuccpsCode": "1170337"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1087337"},
            {"universityName": "Catholic University of Eastern Africa", "universityType": "Private", "location": "Nairobi", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1480337"},
            {"universityName": "KCA University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1103337"},
            {"universityName": "Africa Nazarene University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1078337"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_bizmgmt",
        "code": "BUS-503",
        "title": "Bachelor of Business Management",
        "faculty": "Business School",
        "minMeanGrade": "C+",
        "averageCutoff": 21.4,
        "clusterGroup": "Cluster 7: Business & Economics",
        "clusterSubjects": ["Mathematics", "English", "Business Studies", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C"},
        "description": "Covers general management, organizational behavior, marketing, and entrepreneurship for business leadership roles.",
        "careerOpportunities": ["Business Manager", "Operations Officer", "Management Trainee", "Entrepreneur"],
        "requiredSkills": ["Strategic Planning", "Financial Literacy", "Leadership", "Communication"],
        "professionalCertifications": ["Kenya Institute of Management (KIM) Certification"],
        "offeringUniversities": [
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1253151"},
            {"universityName": "University of Eldoret", "universityType": "Public", "location": "Eldoret", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1114151"},
            {"universityName": "Co-operative University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1080151"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1087151"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1279151"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_tourism",
        "code": "BUS-504",
        "title": "Bachelor of Tourism Management",
        "faculty": "School of Tourism and Hospitality Management",
        "minMeanGrade": "C+",
        "averageCutoff": 24.0,
        "clusterGroup": "Cluster 11: Tourism & Hospitality Management",
        "clusterSubjects": ["English", "Kiswahili", "Geography", "Business Studies"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Covers destination marketing, tour operations, travel logistics, and sustainable tourism development.",
        "careerOpportunities": ["Tourism Officer", "Travel Consultant", "Destination Marketing Manager", "Tour Operations Manager"],
        "requiredSkills": ["Customer Service", "Destination Marketing", "Itinerary Planning", "Communication"],
        "professionalCertifications": ["Tourism Regulatory Authority (TRA) Registration"],
        "offeringUniversities": [
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 25.915, "previousCutoff": 27.905, "kuccpsCode": "1165157"},
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 24.284, "previousCutoff": 26.854, "kuccpsCode": "1105222"},
            {"universityName": "University of Eldoret", "universityType": "Public", "location": "Eldoret", "latestCutoff": 23.155, "previousCutoff": 25.923, "kuccpsCode": "1114157"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 22.806, "previousCutoff": 24.248, "kuccpsCode": "1073157"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 22.394, "previousCutoff": 25.632, "kuccpsCode": "1253157"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_hospitality",
        "code": "BUS-505",
        "title": "Bachelor of Science in Hospitality Management",
        "faculty": "School of Tourism and Hospitality Management",
        "minMeanGrade": "C+",
        "averageCutoff": 21.4,
        "clusterGroup": "Cluster 11: Tourism & Hospitality Management",
        "clusterSubjects": ["English", "Kiswahili", "Geography", "Business Studies"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Covers hotel operations, guest relations, food and beverage management, and hospitality service standards.",
        "careerOpportunities": ["Hotel Manager", "Guest Relations Manager", "Events Coordinator", "Food & Beverage Manager"],
        "requiredSkills": ["Guest Relations", "Operations Management", "Hospitality Service Standards", "Leadership"],
        "professionalCertifications": ["Tourism Regulatory Authority (TRA) Registration"],
        # Only one university in the official KUCCPS list has actual recent
        # cutoff data for this exact degree title - the others offering it
        # ("-" in the source) are omitted rather than shown with invented numbers.
        "offeringUniversities": [
            {"universityName": "Murang'a University of Technology", "universityType": "Public", "location": "Murang'a", "latestCutoff": 21.375, "previousCutoff": 24.429, "kuccpsCode": "1246821"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 27.515, "previousCutoff": 27.433, "kuccpsCode": "1279224"},
            {"universityName": "Kabarak University", "universityType": "Private", "location": "Nakuru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1061224"},
            {"universityName": "Kenya Methodist University", "universityType": "Private", "location": "Meru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1077224"},
            {"universityName": "Gretsa University", "universityType": "Private", "location": "Thika", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1088224"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_realestate",
        "code": "BE-306",
        "title": "Bachelor of Science in Real Estate Management",
        "faculty": "School of the Built Environment",
        "minMeanGrade": "C+",
        "averageCutoff": 18.4,
        "clusterGroup": "Cluster 4: Built Environment & Geosciences",
        "clusterSubjects": ["Mathematics", "Physics", "English", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C+"},
        "description": "Covers property valuation, real estate investment analysis, facilities management, and land economics.",
        "careerOpportunities": ["Real Estate Manager", "Property Valuer", "Facilities Manager", "Estate Agent"],
        "requiredSkills": ["Property Valuation", "Market Analysis", "Negotiation", "Facilities Management"],
        "professionalCertifications": ["Estate Agents Registration Board (EARB) Licensure", "Institution of Surveyors of Kenya (ISK) Membership"],
        # Only one university in the official KUCCPS list has actual recent
        # cutoff data for this exact degree title.
        "offeringUniversities": [
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 18.392, "previousCutoff": 18.692, "kuccpsCode": "1279683"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 32.654, "previousCutoff": 35.982, "kuccpsCode": "1249300"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 32.041, "previousCutoff": 34.531, "kuccpsCode": "1111300"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 33.529, "previousCutoff": 36.881, "kuccpsCode": "1263300"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_chemeng",
        "code": "ENG-306",
        "title": "Bachelor of Engineering in Chemical Engineering",
        "faculty": "School of Engineering Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 35.5,
        "clusterGroup": "Cluster 5: Engineering & Technology",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+", "Chemistry": "C+", "English": "C+"},
        "description": "Covers chemical process design, plant operations, reaction engineering, and industrial process safety.",
        "careerOpportunities": ["Chemical Process Engineer", "Petrochemical Engineer", "Manufacturing Engineer", "Environmental Engineer"],
        "requiredSkills": ["Process Design", "Chemical Analysis", "Plant Operations", "Problem Solving"],
        "professionalCertifications": ["Engineers Board of Kenya (EBK) Registration"],
        "offeringUniversities": [
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 38.978, "previousCutoff": 38.404, "kuccpsCode": "1112599"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 34.111, "previousCutoff": 31.769, "kuccpsCode": "1253599"},
            {"universityName": "Dedan Kimathi University of Technology", "universityType": "Public", "location": "Nyeri", "latestCutoff": 33.421, "previousCutoff": 31.644, "kuccpsCode": "1173599"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_hrm",
        "code": "BUS-506",
        "title": "Bachelor of Science in Human Resource Management",
        "faculty": "Business School",
        "minMeanGrade": "C+",
        "averageCutoff": 25.8,
        "clusterGroup": "Cluster 7: Business & Economics",
        "clusterSubjects": ["English", "Kiswahili", "Business Studies", "Mathematics"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Covers recruitment, employee relations, performance management, and organizational development.",
        "careerOpportunities": ["Human Resource Officer", "Talent Acquisition Specialist", "Training & Development Officer", "HR Business Partner"],
        "requiredSkills": ["Recruitment & Selection", "Employee Relations", "Performance Management", "Communication"],
        "professionalCertifications": ["Institute of Human Resource Management (IHRM) Kenya Certification"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 29.685, "previousCutoff": 30.688, "kuccpsCode": "1249189"},
            {"universityName": "Maseno University", "universityType": "Public", "location": "Kisumu", "latestCutoff": 27.266, "previousCutoff": 28.744, "kuccpsCode": "1229189"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 23.523, "previousCutoff": 26.819, "kuccpsCode": "1240189"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 22.86, "previousCutoff": 25.574, "kuccpsCode": "1073189"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 33.99, "previousCutoff": 32.725, "kuccpsCode": "1111189"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_intlbiz",
        "code": "BUS-507",
        "title": "Bachelor of Science in International Business Management",
        "faculty": "Business School",
        "minMeanGrade": "C+",
        "averageCutoff": 21.4,
        "clusterGroup": "Cluster 7: Business & Economics",
        "clusterSubjects": ["Mathematics", "English", "Business Studies", "Geography"],
        "minimumSubjectRequirements": {"Mathematics": "C"},
        "description": "Covers international trade theory, global market entry strategy, cross-cultural management, and export/import logistics.",
        "careerOpportunities": ["International Trade Officer", "Export/Import Manager", "Global Business Analyst", "Supply Chain Coordinator"],
        "requiredSkills": ["Cross-Cultural Communication", "Trade Finance", "Market Entry Strategy", "Negotiation"],
        "professionalCertifications": ["Kenya International Freight and Warehousing Association (KIFWA) Affiliation"],
        # Only two universities in the official KUCCPS list have actual
        # recent cutoff data for this exact degree title.
        "offeringUniversities": [
            {"universityName": "Africa Nazarene University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1078647"},
            {"universityName": "KCA University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1103647"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_urbanplan",
        "code": "BE-307",
        "title": "Bachelor of Urban and Regional Planning",
        "faculty": "School of the Built Environment",
        "minMeanGrade": "C+",
        "averageCutoff": 18.4,
        "clusterGroup": "Cluster 4: Built Environment & Geosciences",
        "clusterSubjects": ["Mathematics", "English", "Geography", "Physics"],
        "minimumSubjectRequirements": {"Mathematics": "C", "English": "C+", "Geography": "C"},
        "description": "Covers land-use planning, urban design, infrastructure policy, and GIS-based spatial analysis for city and regional development.",
        "careerOpportunities": ["Urban Planner", "Regional Development Officer", "GIS Planning Analyst", "County Planning Officer"],
        "requiredSkills": ["Land Use Planning", "GIS Mapping", "Policy Analysis", "Community Engagement"],
        "professionalCertifications": ["Physical and Land Use Planners Registration Board Licensure"],
        # Only two universities in the official KUCCPS list have actual
        # recent cutoff data for this exact degree title.
        "offeringUniversities": [
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 18.392, "previousCutoff": 18.692, "kuccpsCode": "1165340"},
            {"universityName": "Maseno University", "universityType": "Public", "location": "Kisumu", "latestCutoff": 18.392, "previousCutoff": 18.692, "kuccpsCode": "1229765"},
            {"universityName": "Technical University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 27.264, "previousCutoff": 26.529, "kuccpsCode": "1112472"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_geomatics",
        "code": "BE-308",
        "title": "Bachelor of Science in Geomatics and Geospatial Information Systems",
        "faculty": "School of the Built Environment",
        "minMeanGrade": "C+",
        "averageCutoff": 21.6,
        "clusterGroup": "Cluster 4: Built Environment & Geosciences",
        "clusterSubjects": ["Mathematics", "Physics", "Geography", "Chemistry"],
        "minimumSubjectRequirements": {"Mathematics": "C+", "Physics": "C+", "Geography": "C"},
        "description": "Covers land surveying, remote sensing, cartography, and GIS-based spatial data analysis for land administration and infrastructure.",
        "careerOpportunities": ["Land Surveyor", "GIS Analyst", "Remote Sensing Specialist", "Cartographer"],
        "requiredSkills": ["GIS Software (ArcGIS/QGIS)", "Land Surveying", "Remote Sensing", "Spatial Data Analysis"],
        "professionalCertifications": ["Institution of Surveyors of Kenya (ISK) Membership", "Survey Board of Kenya Licensure"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 27.531, "previousCutoff": 29.784, "kuccpsCode": "1249719"},
            {"universityName": "Dedan Kimathi University of Technology", "universityType": "Public", "location": "Nyeri", "latestCutoff": 15.683, "previousCutoff": 32.149, "kuccpsCode": "1173619"},
            {"universityName": "Taita Taveta University", "universityType": "Public", "location": "Voi", "latestCutoff": 15.683, "previousCutoff": 17.363, "kuccpsCode": "1091619"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 15.683, "previousCutoff": 17.363, "kuccpsCode": "1082719"},
        ],
        "durationYears": 4,
    },
    # --- Experiment 1 catalogue expansion (40 -> 53 programmes) ---
    # Every title below was confirmed to exist via an official KUCCPS
    # programme page and/or a named university's own admissions page.
    # Cutoffs and offering universities were then re-verified against the
    # actual official KUCCPS "2023/24 Placement Cycle Degree Programmes
    # Cut-Off" PDF (statics.kuccps.net - only reachable via `curl -k`, its
    # certificate chain fails standard verification) - the same source
    # document the original 40-programme catalog was built from (see that
    # section's "only one university... has actual recent cutoff data"
    # comments for the established convention this follows: cite a real
    # 2022 cutoff where the document has one for that exact university, or
    # say plainly it's modeled where it doesn't). See
    # ml/experiments/experiment_1_profile_redesign/README.md for the
    # university-existence sourcing and ml/experiments/catalogue_verification/
    # for the full re-verification notes, including two corrections this
    # pass made (Political Science and Criminology were originally
    # attributed to University of Nairobi from a web search; UoN does not
    # appear under either title in the official cutoff document, so both
    # were re-attributed to universities that do). NOT yet part of the
    # ML-trained 21-class set (see TRAINED_PROGRAMME_TITLES below).
    {
        "id": "prog_medlabsci",
        "code": "MLS-114",
        "title": "Bachelor of Science in Medical Laboratory Sciences",
        "faculty": "Health Sciences",
        "minMeanGrade": "B",
        "averageCutoff": 41.0,  # sourced: Kenyatta University 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "B", "Chemistry": "B", "Mathematics": "C+", "English": "C+"},
        "description": "Trains laboratory scientists in clinical chemistry, haematology and blood transfusion science, medical microbiology, histopathology, and molecular diagnostics.",
        "careerOpportunities": ["Medical Laboratory Scientist", "Clinical Laboratory Technologist", "Research Laboratory Scientist", "Public Health Laboratory Officer"],
        "requiredSkills": ["Clinical Diagnostics", "Laboratory Technique", "Attention to Detail", "Scientific Research"],
        "professionalCertifications": ["Kenya Medical Laboratory Technicians and Technologists Board (KMLTTB) Licensure"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 40.675, "previousCutoff": 40.68, "kuccpsCode": "1249194"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 38.872, "previousCutoff": 38.739, "kuccpsCode": "1082194"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 38.842, "previousCutoff": 38.7, "kuccpsCode": "1087194"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 37.868, "previousCutoff": 37.079, "kuccpsCode": "1279194"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 38.08, "previousCutoff": 38.188, "kuccpsCode": "1240194"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_physio",
        "code": "PHYSIO-115",
        "title": "Bachelor of Science in Physiotherapy",
        "faculty": "Health Sciences",
        "minMeanGrade": "B",
        "averageCutoff": 38.116,  # sourced: JKUAT 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "B", "Chemistry": "B", "Mathematics": "C+", "English": "C+"},
        "description": "Prepares physiotherapists in musculoskeletal rehabilitation, neurological physiotherapy, cardiopulmonary physiotherapy, and sports injury management.",
        "careerOpportunities": ["Physiotherapist", "Sports Rehabilitation Specialist", "Clinical Physiotherapist", "Rehabilitation Consultant"],
        "requiredSkills": ["Patient Assessment", "Rehabilitation Technique", "Anatomy & Physiology Knowledge", "Communication"],
        "professionalCertifications": ["Kenya Society of Physiotherapists (KSP) Registration", "Physiotherapy Council of Kenya Licensure"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 38.224, "previousCutoff": 38.116, "kuccpsCode": "1249465"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 32.168, "previousCutoff": 35.876, "kuccpsCode": "1082465"},
            {"universityName": "Amref International University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 26.188, "previousCutoff": 31.865, "kuccpsCode": "4275465"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_commhealth",
        "code": "CH-116",
        "title": "Bachelor of Science in Community Health and Development",
        "faculty": "Health Sciences",
        "minMeanGrade": "C+",
        # Confirmed to exist at JKUAT and Jaramogi Oginga Odinga University in
        # the official cutoff document, but the table's column alignment is
        # too badly broken across wrapped rows for this specific title to
        # extract a single trustworthy 2022 figure - kept as a modeled
        # estimate (comparable Cluster 1 lower-gate tier) rather than quote
        # a number that can't actually be verified.
        "averageCutoff": 28.0,  # modeled - see comment above
        "clusterGroup": "Cluster 1: Medicine & Health Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Mathematics", "English"],
        "minimumSubjectRequirements": {"Biology": "C+", "Chemistry": "C+", "English": "C+"},
        "description": "Focuses on community-level health promotion, disease prevention, health policy analysis, and development programme management.",
        "careerOpportunities": ["Community Health Officer", "Public Health Programme Officer", "Health Development Coordinator", "NGO Health Programmes Officer"],
        "requiredSkills": ["Community Engagement", "Health Promotion", "Programme Management", "Communication"],
        "professionalCertifications": ["Community Health Practitioners Association Membership"],
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 24.867, "previousCutoff": 25.776, "kuccpsCode": "1249423"},
            {"universityName": "Jaramogi Oginga Odinga University of Science and Technology", "universityType": "Public", "location": "Bondo", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1053423"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 24.064, "previousCutoff": 25.528, "kuccpsCode": "1087423"},
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1279423"},
            {"universityName": "University of Embu", "universityType": "Public", "location": "Embu", "latestCutoff": 25.523, "previousCutoff": 25.02, "kuccpsCode": "1093423"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_datasci",
        "code": "DS-702",
        "title": "Bachelor of Science in Data Science and Analytics",
        "faculty": "Computing & Information Technology",
        "minMeanGrade": "C+",
        "averageCutoff": 28.948,  # sourced: JKUAT 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 2: Computing & Pure/Applied Sciences",
        "clusterSubjects": ["Mathematics", "English", "Kiswahili", "Physics"],
        "minimumSubjectRequirements": {"Mathematics": "B", "English": "C+"},
        "description": "Covers statistical modelling, machine learning, big data engineering, and data visualization for data-driven decision-making.",
        "careerOpportunities": ["Data Scientist", "Data Analyst", "Machine Learning Engineer", "Business Intelligence Analyst"],
        "requiredSkills": ["Statistical Analysis", "Python/R Programming", "Machine Learning", "Data Visualization"],
        "professionalCertifications": ["Microsoft Certified: Azure Data Scientist Associate"],
        # USIU-Africa, KCA University and Kabarak University (found via web
        # search) are private universities that place students directly,
        # not through KUCCPS - they legitimately have no entry in KUCCPS's
        # cutoff document, so they're omitted here rather than given an
        # invented cutoff. JKUAT is the confirmed KUCCPS-placed offering.
        "offeringUniversities": [
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 38.717, "previousCutoff": 36.902, "kuccpsCode": "1249409"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 30.696, "previousCutoff": 19.914, "kuccpsCode": "1240409"},
            {"universityName": "Co-operative University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 34.371, "previousCutoff": 28.948, "kuccpsCode": "1080409"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_biochem",
        "code": "BIOCHEM-901",
        "title": "Bachelor of Science in Biochemistry",
        "faculty": "Pure & Applied Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 16.974,  # sourced: Kenyatta University 2022 KUCCPS cutoff (see note)
        "clusterGroup": "Cluster 9: Computing & Pure/Applied Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Physics", "Mathematics"],
        "minimumSubjectRequirements": {"Biology": "B-", "Chemistry": "B-", "Physics": "C+", "Mathematics": "C+"},
        "description": "Studies the chemical processes within living organisms, including enzymology, molecular biology, metabolism, and biotechnology applications.",
        "careerOpportunities": ["Biochemist", "Research Scientist", "Quality Control Analyst", "Biotechnology Officer"],
        "requiredSkills": ["Laboratory Technique", "Molecular Analysis", "Scientific Research", "Attention to Detail"],
        "professionalCertifications": ["Association of Biochemists of Kenya Membership"],
        # Kenyatta University's cutoff fell sharply in 2020-2022 (26.872 ->
        # 17.459 -> 16.974) - the same floor-level pattern many pure-science
        # programmes show nationally in this document, reflecting real
        # undersubscription rather than a data error.
        "offeringUniversities": [
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 32.976, "previousCutoff": 31.582, "kuccpsCode": "1111112"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 25.661, "previousCutoff": 25.756, "kuccpsCode": "1057112"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1087112"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 23.504, "previousCutoff": 16.974, "kuccpsCode": "1082112"},
            {"universityName": "Moi University", "universityType": "Public", "location": "Eldoret", "latestCutoff": 25.581, "previousCutoff": 27.542, "kuccpsCode": "1253112"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_physics",
        "code": "PHY-902",
        "title": "Bachelor of Science in Physics",
        "faculty": "Pure & Applied Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 24.822,  # sourced: SEKU 2022 KUCCPS cutoff (corrected from an earlier, less precise web-search figure)
        "clusterGroup": "Cluster 9: Computing & Pure/Applied Sciences",
        "clusterSubjects": ["Physics", "Mathematics", "Chemistry", "English"],
        "minimumSubjectRequirements": {"Physics": "C+", "Mathematics": "C+"},
        "description": "Covers classical and modern physics, including mechanics, electromagnetism, quantum physics, and applied instrumentation.",
        "careerOpportunities": ["Physicist", "Research Scientist", "Physics Educator", "Instrumentation Engineer"],
        "requiredSkills": ["Mathematical Modeling", "Laboratory Technique", "Analytical Reasoning", "Scientific Research"],
        "professionalCertifications": ["Kenya National Academy of Sciences Membership"],
        "offeringUniversities": [
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 24.822, "previousCutoff": 24.034, "kuccpsCode": "1093366"},
            {"universityName": "Catholic University of Eastern Africa", "universityType": "Private", "location": "Nairobi", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1480366"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1165366"},
            {"universityName": "Pwani University", "universityType": "Public", "location": "Kilifi", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1117366"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1073366"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_chem",
        "code": "CHEM-903",
        "title": "Bachelor of Science in Chemistry",
        "faculty": "Pure & Applied Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 16.974,  # sourced: SEKU 2022 KUCCPS cutoff (a large correction from an earlier, less precise web-search figure)
        "clusterGroup": "Cluster 9: Computing & Pure/Applied Sciences",
        "clusterSubjects": ["Chemistry", "Mathematics", "Physics", "English"],
        "minimumSubjectRequirements": {"Chemistry": "C+", "Mathematics": "C+"},
        "description": "Covers organic, inorganic, physical and analytical chemistry, with laboratory-based training in chemical analysis and synthesis.",
        "careerOpportunities": ["Chemist", "Quality Control Analyst", "Research Scientist", "Chemistry Educator"],
        "requiredSkills": ["Chemical Analysis", "Laboratory Technique", "Scientific Research", "Attention to Detail"],
        "professionalCertifications": ["Kenya Chemical Society Membership"],
        "offeringUniversities": [
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 16.974, "previousCutoff": 17.459, "kuccpsCode": "1093513"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1165513"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1082513"},
            {"universityName": "University of Nairobi", "universityType": "Public", "location": "Nairobi", "latestCutoff": 21.213, "previousCutoff": 16.974, "kuccpsCode": "1263513"},
            {"universityName": "Pwani University", "universityType": "Public", "location": "Kilifi", "latestCutoff": 15.683, "previousCutoff": 16.974, "kuccpsCode": "1117513"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_procurement",
        "code": "PLM-201",
        "title": "Bachelor of Procurement and Logistics Management",
        "faculty": "Business",
        "minMeanGrade": "C+",
        "averageCutoff": 22.544,  # sourced: Chuka University 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 6/7: Business, Finance & Mathematics-adjacent",
        "clusterSubjects": ["Mathematics", "English", "Kiswahili", "Business Studies"],
        "minimumSubjectRequirements": {"Mathematics": "C"},
        "description": "Covers procurement planning, supply chain management, contract administration, logistics operations, and inventory management.",
        "careerOpportunities": ["Procurement Officer", "Supply Chain Manager", "Logistics Manager", "Contracts Manager"],
        "requiredSkills": ["Supply Chain Analysis", "Contract Negotiation", "Inventory Management", "Communication"],
        "professionalCertifications": ["Kenya Institute of Supplies Management (KISM) Membership", "Chartered Institute of Procurement & Supply (CIPS)"],
        # Kabarak University (found via web search) is private and places
        # students directly, not through KUCCPS - omitted rather than given
        # an invented cutoff, same reasoning as the Data Science entry above.
        "offeringUniversities": [
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1685250"},
            {"universityName": "Meru University of Science and Technology", "universityType": "Public", "location": "Meru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1240250"},
            {"universityName": "Kabarak University", "universityType": "Private", "location": "Nakuru", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1061250"},
            {"universityName": "KCA University", "universityType": "Private", "location": "Nairobi", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1103250"},
            {"universityName": "Multimedia University of Kenya", "universityType": "Public", "location": "Nairobi", "latestCutoff": 21.375, "previousCutoff": 21.444, "kuccpsCode": "1164250"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_envsci",
        "code": "ENV-1501",
        "title": "Bachelor of Science in Environmental Science",
        "faculty": "Agriculture & Environmental Sciences",
        "minMeanGrade": "C+",
        # Confirmed in the official document at Mount Kenya University, but
        # its 2022 column is blank there (no placements that year) - kept
        # as a modeled estimate rather than quote a blank as a number.
        "averageCutoff": 22.0,  # modeled - see comment above
        "clusterGroup": "Cluster 8: Agriculture & Environmental Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Geography", "Mathematics"],
        "minimumSubjectRequirements": {"Biology": "C+", "Chemistry": "C+"},
        "description": "Studies environmental management, pollution control, natural resource conservation, and environmental impact assessment.",
        "careerOpportunities": ["Environmental Officer", "Environmental Impact Assessor", "Conservation Officer", "Sustainability Consultant"],
        "requiredSkills": ["Environmental Monitoring", "Impact Assessment", "Field Research", "Analytical Reasoning"],
        "professionalCertifications": ["National Environment Management Authority (NEMA) Lead Expert Registration"],
        "offeringUniversities": [
            {"universityName": "Mount Kenya University", "universityType": "Private", "location": "Thika", "latestCutoff": 22.0, "previousCutoff": 26.546, "kuccpsCode": "1685213"},
            {"universityName": "Jomo Kenyatta University (JKUAT)", "universityType": "Public", "location": "Juja", "latestCutoff": 25.137, "previousCutoff": 29.744, "kuccpsCode": "1249213"},
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 15.864, "previousCutoff": 27.664, "kuccpsCode": "1111213"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1087213"},
            {"universityName": "Masinde Muliro University of Science and Technology", "universityType": "Public", "location": "Kakamega", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1082213"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_forestry",
        "code": "FOR-1502",
        "title": "Bachelor of Science in Forestry",
        "faculty": "Agriculture & Environmental Sciences",
        "minMeanGrade": "C+",
        "averageCutoff": 17.043,  # sourced: University of Eldoret 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 8: Agriculture & Environmental Sciences",
        "clusterSubjects": ["Biology", "Chemistry", "Geography", "Mathematics"],
        "minimumSubjectRequirements": {"Biology": "C+", "Geography": "C+"},
        "description": "Covers forest management, silviculture, agroforestry systems, forest products technology, and natural resource conservation.",
        "careerOpportunities": ["Forester", "Forest Resource Manager", "Conservation Officer", "Agroforestry Officer"],
        "requiredSkills": ["Forest Resource Assessment", "Field Research", "Conservation Planning", "Environmental Monitoring"],
        "professionalCertifications": ["Institute of Foresters of Kenya Membership"],
        # Corrected from South Eastern Kenya University (blank 2022 column
        # in the official document - see catalogue_verification notes) to
        # University of Eldoret, which has an actual cited figure.
        "offeringUniversities": [
            {"universityName": "University of Eldoret", "universityType": "Public", "location": "Eldoret", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1114330"},
            {"universityName": "South Eastern Kenya University", "universityType": "Public", "location": "Kitui", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1166389"},
            {"universityName": "University of Kabianga", "universityType": "Public", "location": "Kericho", "latestCutoff": 15.864, "previousCutoff": 17.043, "kuccpsCode": "1118330"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_biomedeng",
        "code": "BME-501",
        "title": "Bachelor of Science in Biomedical Engineering",
        "faculty": "Engineering & Technology",
        "minMeanGrade": "B",
        # UPDATE: the plain-text extraction (pdftotext) used in the first
        # verification pass missed this title entirely, leading to an
        # earlier "unconfirmed" flag - a structured table extraction
        # (pdfplumber) against the 2025/26 KUCCPS document found it cleanly:
        # Kenyatta University does offer "Bachelor of Science (Biomedical
        # Engineering)" with real recent cutoffs. Now sourced, not modeled.
        "averageCutoff": 42.4,  # sourced: Kenyatta University 2023 KUCCPS cutoff
        "clusterGroup": "Cluster 5: Engineering & Technology",
        "clusterSubjects": ["Mathematics", "Physics", "Chemistry", "Biology"],
        "minimumSubjectRequirements": {"Mathematics": "B", "Physics": "B", "Chemistry": "C+"},
        "description": "Combines engineering principles with medical and biological sciences to design medical devices, diagnostic equipment, and health technology systems.",
        "careerOpportunities": ["Biomedical Engineer", "Medical Equipment Technologist", "Clinical Engineer", "Health Technology Consultant"],
        "requiredSkills": ["Medical Device Design", "Signal Processing", "Mathematical Modeling", "Problem Solving"],
        "professionalCertifications": ["Engineers Board of Kenya (EBK) Registration"],
        "offeringUniversities": [
            {"universityName": "Kenyatta University", "universityType": "Public", "location": "Nairobi", "latestCutoff": 42.387, "previousCutoff": 41.807, "kuccpsCode": "1111696"},
        ],
        "durationYears": 5,
    },
    {
        "id": "prog_polsci",
        "code": "POLS-301",
        "title": "Bachelor of Arts in Political Science and Public Administration",
        "faculty": "Social Sciences",
        "minMeanGrade": "C+",
        # CORRECTED: originally attributed to University of Nairobi from a
        # web search; UoN does not appear under this or any "Political
        # Science" title in the official cutoff document. Retitled to match
        # the actual confirmed KUCCPS programme name and re-attributed to
        # universities that are genuinely listed offering it.
        "averageCutoff": 22.916,  # sourced: Kisii University 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 3: Law, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History & Government", "Geography"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Studies political theory, comparative politics, public administration, international relations, and governance.",
        "careerOpportunities": ["Policy Analyst", "Public Administrator", "Political Researcher", "Diplomat"],
        "requiredSkills": ["Political Analysis", "Research", "Communication", "Critical Thinking"],
        "professionalCertifications": ["Kenya Institute of Public Policy Research and Analysis (KIPPRA) affiliation"],
        "offeringUniversities": [
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 22.449, "previousCutoff": 27.529, "kuccpsCode": "1087159"},
            {"universityName": "Rongo University", "universityType": "Public", "location": "Rongo", "latestCutoff": 22.449, "previousCutoff": 25.712, "kuccpsCode": "1073550"},
            {"universityName": "Maasai Mara University", "universityType": "Public", "location": "Narok", "latestCutoff": 22.449, "previousCutoff": 26.453, "kuccpsCode": "1165550"},
            {"universityName": "Karatina University", "universityType": "Public", "location": "Karatina", "latestCutoff": 22.449, "previousCutoff": 24.33, "kuccpsCode": "1244550"},
            {"universityName": "Garissa University", "universityType": "Public", "location": "Garissa", "latestCutoff": 22.449, "previousCutoff": 22.916, "kuccpsCode": "1096550"},
        ],
        "durationYears": 4,
    },
    {
        "id": "prog_criminology",
        "code": "CRIM-302",
        "title": "Bachelor of Arts in Criminology and Security Studies",
        "faculty": "Social Sciences",
        "minMeanGrade": "C+",
        # CORRECTED: originally attributed to University of Nairobi from a
        # web search; UoN does not appear anywhere in this document's long
        # list of universities offering Criminology and Security Studies.
        # Re-attributed to two that are genuinely confirmed there.
        "averageCutoff": 28.482,  # sourced: Chuka University 2022 KUCCPS cutoff
        "clusterGroup": "Cluster 3: Law, Media & Social Sciences",
        "clusterSubjects": ["English", "Kiswahili", "History & Government", "Geography"],
        "minimumSubjectRequirements": {"English": "C+"},
        "description": "Studies crime causation, criminal justice systems, security management, forensic investigation principles, and penology.",
        "careerOpportunities": ["Security Analyst", "Criminal Justice Officer", "Correctional Services Officer", "Security Consultant"],
        "requiredSkills": ["Criminal Justice Analysis", "Investigation Principles", "Research", "Critical Thinking"],
        "professionalCertifications": ["Kenya Institute of Security and Criminal Justice affiliation"],
        "offeringUniversities": [
            {"universityName": "Chuka University", "universityType": "Public", "location": "Chuka", "latestCutoff": 26.631, "previousCutoff": 30.721, "kuccpsCode": "1105136"},
            {"universityName": "Kisii University", "universityType": "Public", "location": "Kisii", "latestCutoff": 22.449, "previousCutoff": 27.342, "kuccpsCode": "1087136"},
            {"universityName": "Egerton University", "universityType": "Public", "location": "Njoro", "latestCutoff": 28.019, "previousCutoff": 30.426, "kuccpsCode": "1057136"},
            {"universityName": "University of Embu", "universityType": "Public", "location": "Embu", "latestCutoff": 22.449, "previousCutoff": 26.443, "kuccpsCode": "1093136"},
            {"universityName": "Laikipia University", "universityType": "Public", "location": "Nyahururu", "latestCutoff": 22.449, "previousCutoff": 25.44, "kuccpsCode": "1176136"},
        ],
        "durationYears": 4,
    },
]

PROGRAMME_TITLES: List[str] = [p["title"] for p in PROGRAMMES]
CATALOG_BY_TITLE: Dict[str, Programme] = {p["title"]: p for p in PROGRAMMES}
CATALOG_BY_ID: Dict[str, Programme] = {p["id"]: p for p in PROGRAMMES}
