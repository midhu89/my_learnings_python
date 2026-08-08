from pptx import Presentation
from pptx.util import Inches

# Create a presentation object
prs = Presentation()

# Slide 1: Title Slide
slide_1 = prs.slides.add_slide(prs.slide_layouts[0])
title = slide_1.shapes.title
subtitle = slide_1.placeholders[1]
title.text = "Research on Substance Use Disorder Prevalence, Severity, and Psychological Distress"
subtitle.text = "Using the ASSIST Tool & Kessler’s Psychological Distress Scale (K10)\nYour Name, Institution, Date"

# Slide 2: Introduction
slide_2 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_2.shapes.title
title.text = "Introduction"
content = slide_2.shapes.placeholders[1].text = (
    "• Overview of Substance Use Disorder (SUD)\n"
    "• Importance of studying SUD prevalence and severity\n"
    "• Introduction to tools: ASSIST (Alcohol, Smoking, and Substance Involvement Screening Test)\n"
    "• Kessler Psychological Distress Scale (K10)"
)

# Slide 3: Research Objectives
slide_3 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_3.shapes.title
title.text = "Research Objectives"
content = slide_3.shapes.placeholders[1].text = (
    "• Assess the prevalence of SUD in a specific population\n"
    "• Determine the severity of substance use using the ASSIST tool\n"
    "• Measure the incidence of psychological distress using the Kessler K10 scale"
)

# Slide 4: Methodology
slide_4 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_4.shapes.title
title.text = "Methodology"
content = slide_4.shapes.placeholders[1].text = (
    "• Study Design: Cross-sectional/observational\n"
    "• Sample Population: Demographics (age, gender, etc.)\n"
    "• Tools Used:\n"
    "   - ASSIST: for identifying substance involvement\n"
    "   - K10: for measuring psychological distress\n"
    "• Data Collection: Surveys, interviews, etc."
)

# Slide 5: SUD Prevalence
slide_5 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_5.shapes.title
title.text = "Substance Use Disorder (SUD) Prevalence"
content = slide_5.shapes.placeholders[1].text = (
    "• Definition of SUD\n"
    "• Overview of SUD prevalence in the sample population\n"
    "• X% of participants had SUD, breakdown by substance"
)

# Slide 6: Severity of Substance Use (ASSIST)
slide_6 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_6.shapes.title
title.text = "Severity of Substance Use (ASSIST)"
content = slide_6.shapes.placeholders[1].text = (
    "• Explanation of ASSIST tool\n"
    "• Scoring: low, moderate, and high-risk categories\n"
    "• Findings: X% low risk, X% moderate risk, X% high risk\n"
    "• Graph: ASSIST scores distribution"
)

# Slide 7: Psychological Distress (Kessler K10)
slide_7 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_7.shapes.title
title.text = "Psychological Distress (Kessler K10)"
content = slide_7.shapes.placeholders[1].text = (
    "• Overview of Kessler Psychological Distress Scale (K10)\n"
    "• Scoring: Mild, Moderate, Severe distress\n"
    "• Findings: X% reported mild, moderate, severe distress\n"
    "• Graph: Psychological distress levels"
)

# Slide 8: Correlation Between SUD and Psychological Distress
slide_8 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_8.shapes.title
title.text = "Correlation Between SUD and Psychological Distress"
content = slide_8.shapes.placeholders[1].text = (
    "• Relationship between substance use and psychological distress\n"
    "• Key statistics/correlations from research\n"
    "• Example: Those with high SUD severity show X% higher distress levels"
)

# Slide 9: Discussion
slide_9 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_9.shapes.title
title.text = "Discussion"
content = slide_9.shapes.placeholders[1].text = (
    "• Key findings:\n"
    "   - Prevalence rates of SUD\n"
    "   - Severity based on ASSIST\n"
    "   - Psychological distress findings using K10\n"
    "• Implications for public health interventions\n"
    "• Study limitations (e.g., sample size, bias)"
)

# Slide 10: Conclusion
slide_10 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_10.shapes.title
title.text = "Conclusion"
content = slide_10.shapes.placeholders[1].text = (
    "• Summary of findings\n"
    "• Importance of addressing both substance use and psychological distress\n"
    "• Recommendations for future research and policy changes"
)

# Slide 11: References
slide_11 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_11.shapes.title
title.text = "References"
content = slide_11.shapes.placeholders[1].text = "• List all sources and references used in the research"

# Slide 12: Q&A
slide_12 = prs.slides.add_slide(prs.slide_layouts[1])
title = slide_12.shapes.title
title.text = "Q&A"
content = slide_12.shapes.placeholders[1].text = "• Questions and Answers"

# Save the presentation
ppt_file = "/mnt/data/Research_SUD_Presentation.pptx"
prs.save(ppt_file)

ppt_file
