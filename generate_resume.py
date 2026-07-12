from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER

DARK = HexColor("#1a2b4a")
ACCENT = HexColor("#2563a8")
GREY = HexColor("#444444")
LIGHT_GREY = HexColor("#666666")
LINE = HexColor("#c9d3e0")

import os

OUTPUT_PATH = os.environ.get("RESUME_OUTPUT", "Teerit_Ploensin_Resume.pdf")

doc = SimpleDocTemplate(
    OUTPUT_PATH,
    pagesize=A4,
    leftMargin=15 * mm, rightMargin=15 * mm,
    topMargin=7 * mm, bottomMargin=6 * mm,
)
styles = getSampleStyleSheet()

name_style = ParagraphStyle("name", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=20, textColor=DARK, alignment=TA_CENTER, spaceAfter=2, leading=22)
title_style = ParagraphStyle("subtitle", parent=styles["Normal"], fontName="Helvetica",
    fontSize=11, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=3, leading=13)
contact_style = ParagraphStyle("contact", parent=styles["Normal"], fontName="Helvetica",
    fontSize=8.7, textColor=LIGHT_GREY, alignment=TA_CENTER, spaceAfter=2, leading=11)
section_style = ParagraphStyle("section", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=10.4, textColor=DARK, spaceBefore=3, spaceAfter=1.0, leading=12)
role_style = ParagraphStyle("role", parent=styles["Normal"], fontName="Helvetica-Bold",
    fontSize=10, textColor=DARK, spaceAfter=0, leading=12)
company_style = ParagraphStyle("company", parent=styles["Normal"], fontName="Helvetica",
    fontSize=9.3, textColor=ACCENT, spaceAfter=1, leading=11)
date_style = ParagraphStyle("date", parent=styles["Normal"], fontName="Helvetica-Oblique",
    fontSize=8.7, textColor=LIGHT_GREY, alignment=TA_LEFT, leading=11)
body_style = ParagraphStyle("body", parent=styles["Normal"], fontName="Helvetica",
    fontSize=9.2, textColor=GREY, alignment=TA_LEFT, leading=12, spaceAfter=2)
bullet_style = ParagraphStyle("bullet", parent=styles["Normal"], fontName="Helvetica",
    fontSize=9.0, textColor=GREY, leading=10.6, leftIndent=10, bulletIndent=0, spaceAfter=0.8)
skill_style = ParagraphStyle("skill", parent=styles["Normal"], fontName="Helvetica",
    fontSize=9.0, textColor=GREY, leading=10.5, spaceAfter=0.8)

story = []

def section(title):
    story.append(Paragraph(title.upper(), section_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=LINE, spaceBefore=1, spaceAfter=3))

def bullet(text):
    story.append(Paragraph(text, bullet_style, bulletText="\u2022"))

def job(role, company, dates, project=None):
    left = Paragraph(role, role_style)
    right = Paragraph(dates, date_style)
    t = Table([[left, right]], colWidths=[125 * mm, 55 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
    ]))
    story.append(t)
    comp = company if not project else f"{company} &nbsp;\u2022&nbsp; <i>{project}</i>"
    story.append(Paragraph(comp, company_style))
    story.append(Spacer(1, 0.3))

# ===== HEADER =====
story.append(Paragraph("TEERIT PLOENSIN", name_style))
story.append(Paragraph("Senior Backend Engineer &nbsp;|&nbsp; Banking &amp; Fintech", title_style))
story.append(Paragraph(
    "teeritploensin@gmail.com&nbsp;&nbsp;|&nbsp;&nbsp;+66-86-388-2670"
    "&nbsp;&nbsp;|&nbsp;&nbsp;Bangkok, Thailand"
    "&nbsp;&nbsp;|&nbsp;&nbsp;linkedin.com/in/teeritp-4537521b4",
    contact_style))
story.append(Spacer(1, 3))

# ===== SUMMARY =====
section("Professional Summary")
story.append(Paragraph(
    "Backend Engineer with 5+ years building scalable, cloud-native banking systems for "
    "Thailand's leading banks \u2014 from consumer mobile banking (MAKE by KBank, ttb touch) "
    "to mission-critical core banking. Specialized in Go/Java microservices, event-driven "
    "architecture, and Kubernetes on GCP, with rare legacy core-banking depth (MUMPS/PSL).",
    body_style))

# ===== EXPERIENCE =====
section("Experience")

job("Innovation Engineer", "KASIKORN Business-Technology Group (KBTG)",
    "Nov 2023 \u2013 Present", "MAKE by KBank \u2013 Mobile Banking")
bullet("Develop and maintain cloud-native Go backend services powering digital-banking "
       "features for MAKE by KBank, built for high-volume customer transactions.")
bullet("Design scalable microservices with Go, MongoDB, and event-driven architecture "
       "to sustain reliable, low-latency banking workloads.")
bullet("Deploy and operate workloads on Google Kubernetes Engine (GKE) and GCP, owning "
       "system reliability and operational excellence.")
bullet("Lead production support, incident investigation, and root-cause analysis for "
       "customer-facing services; drive performance and infrastructure optimizations.")
bullet("Contribute to CI/CD automation and cloud-native practices; participate in "
       "architecture reviews and operational readiness for new launches.")
story.append(Spacer(1, 0.6))

job("Software Engineer", "KASIKORN Business-Technology Group (KBTG)",
    "Apr 2023 \u2013 Nov 2023", "Core Banking System")
bullet("Built and maintained backend services for mission-critical core banking in Go, "
       "ensuring reliability, performance, and regulatory compliance.")
bullet("Worked with GT.M/YottaDB and legacy core-banking technologies \u2014 MUMPS and "
       "Profile Scripting Language (PSL) \u2014 to enhance core banking processes.")
bullet("Built CI/CD pipelines (GitLab CI, Jenkins) and automated operations via shell "
       "scripting, improving deployment consistency and reducing manual effort.")
bullet("Developed integration-testing frameworks with Robot Framework to validate "
       "end-to-end service connectivity.")
story.append(Spacer(1, 0.6))

job("Software Engineer", "ttb (TMBThanachart) \u2013 ttb spark",
    "Sep 2022 \u2013 Apr 2023", "ttb touch \u2013 Mobile Banking")
bullet("Implemented backend microservices in Java Spring Boot for the ttb touch mobile "
       "banking application.")
bullet("Deployed and configured services on OpenShift using Helm for configuration "
       "management.")
bullet("Delivered features with Java 11, Spring Boot, Hibernate, PL/SQL, Redis, "
       "Liquibase, and MongoDB, collaborating across cross-functional teams.")
story.append(Spacer(1, 0.6))

job("Java Software Engineer", "Bank of Ayudhya (Krungsri)",
    "Oct 2021 \u2013 Sep 2022", "Cash Management System")
bullet("Implemented backend APIs with Java Spring Boot and Spring MVC for a corporate "
       "cash-management platform, hosted on OpenShift.")
bullet("Automated builds and deployments with Maven, GitLab, and Jenkins across "
       "environments.")
bullet("Partnered with business teams and external vendors to deliver customized "
       "product offerings; stack included Spring Batch, Hibernate, MySQL, PL/SQL, Redis.")
story.append(Spacer(1, 0.6))

job("Java Microservices Developer", "Accenture",
    "Apr 2021 \u2013 Oct 2021", "Corporate Portal Banking")
bullet("Built event-driven microservices with Spring Boot, Spring Cloud Stream, and "
       "Confluent Kafka, deployed on Kubernetes.")
bullet("Applied Test-Driven Development (TDD) and collaborated with a distributed team "
       "across Accenture Malaysia and multiple countries.")
story.append(Spacer(1, 0.6))

job("Software Engineer (Full Stack)", "Deverhood",
    "Jan 2020 \u2013 Apr 2021", "Exam+ \u2013 Online Examination Platform")
bullet("Designed shared services and built GraphQL microservices in Spring Boot "
       "integrated with ReactJS web applications.")
bullet("Deployed Docker containers on Kubernetes and managed production MongoDB "
       "environments.")
story.append(Spacer(1, 0.6))

job("Data Analyst", "Deverhood", "May 2019 \u2013 Dec 2019", "Healthcare Analytics")
bullet("Built a gas-pressure predictor from sensor data using regression models "
       "(Python, scikit-learn, Pandas), validated with a PTT engineering team.")

# ===== SKILLS =====
section("Technical Skills")
story.append(Paragraph("<b>Languages &amp; Backend:</b> Go, Java, Python, TypeScript, MUMPS/PSL &nbsp;|&nbsp; Spring Boot, Gin, FastAPI, GraphQL, REST, Spring Cloud Stream", skill_style))
story.append(Paragraph("<b>Data &amp; Messaging:</b> MongoDB, MySQL, Redis, PL/SQL, GT.M/YottaDB &nbsp;|&nbsp; Kafka, GCP Pub/Sub", skill_style))
story.append(Paragraph("<b>Cloud, DevOps &amp; Testing:</b> Kubernetes, GKE, Docker, GCP, OpenShift, Helm, Jenkins, GitLab CI/CD, Terraform, Liquibase, Robot Framework, TDD", skill_style))
story.append(Paragraph("<b>Certifications:</b> Google Cloud Associate Cloud Engineer &nbsp;&bull;&nbsp; Developing Applications with Cloud Run Functions (GCP)", skill_style))

# ===== EDUCATION =====
section("Education")
story.append(Paragraph("<b>M.Sc. Computer Science</b> \u2014 Chulalongkorn University, 2021 &nbsp;&nbsp;|&nbsp;&nbsp; <b>B.Sc. Physics</b> \u2014 Chulalongkorn University, 2018", skill_style))

doc.build(story)
print(f"Resume written to {OUTPUT_PATH}")
