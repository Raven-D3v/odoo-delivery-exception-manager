# Delivery Exception Manager — Odoo Custom Module

![Delivery Exception Manager](src/image.png)

**A custom Odoo module for recording, tracking, and resolving delivery problems in one place.**

![ERP](https://img.shields.io/badge/ERP-Odoo%20Community-714B67?logo=odoo&logoColor=white)
![Project](https://img.shields.io/badge/Project-Self--Directed-blue)
![Focus](https://img.shields.io/badge/Focus-ERP%20Development-green)
![Language](https://img.shields.io/badge/Language-Python-yellow)

---

## 1. The Business Problem

Imagine managing deliveries for a business.

Some deliveries are delayed, products arrive damaged, or customers are unavailable.

Without a proper tracking system, employees may rely on messages, spreadsheets, or verbal updates.

This can lead to:

- Unreported delivery problems.
- Forgotten follow-ups.
- Unclear employee responsibilities.
- Difficulty tracking unresolved issues.
- Missing records of how problems were solved.

**The problem:** Delivery issues become difficult to monitor when there is no centralized tracking process.

## 2. As-Is vs. To-Be

| As-Is: Manual Tracking | To-Be: Odoo Delivery Exception Manager |
|---|---|
| Issues reported through messages | Issues recorded in one system |
| Follow-ups managed manually | Status tracked in Odoo |
| Responsibilities are unclear | Employee assignment |
| Priorities are not standardized | Low, Medium, High, Urgent |
| Resolution details may be forgotten | Resolution notes recorded |

**Expected value:** Better visibility, accountability, and organization of delivery-related problems.

*Note: These are proposed improvements, not measured results from an actual business deployment.*

## 3. The Proposed Solution

A custom Odoo module that connects delivery records with a dedicated issue-tracking process.

| Feature | Business Purpose |
|---|---|
| Delivery Reference | Link an issue to an existing delivery |
| Customer Information | Automatically retrieve the related customer |
| Issue Type | Identify the delivery problem |
| Reason | Record the possible cause |
| Priority | Identify which issues need attention first |
| Assigned Employee | Establish responsibility |
| Status Tracking | Monitor issue progress |
| Resolution Note | Document how the issue was handled |

### Issue Management Workflow

```text
Delivery Problem
       |
       v
  Create Exception
       |
       v
   New Status
       |
       v
  Under Review
       |
       v
 Add Resolution Note
       |
       v
 Resolved
```

## 4. Odoo System Walkthrough

### 01 — Delivery Exception Records

View recorded delivery issues in one centralized list.

![Delivery Exception List](src/image%20(1).png)

*List of delivery exceptions showing delivery reference, customer, issue type, priority, assigned employee, and status.*

### 02 — Create a Delivery Exception

Select an existing delivery and record the problem.

![Delivery Exception Form](src/image%20(2).png)

*Form containing delivery details, customer information, issue type, reason, priority, and employee assignment.*

### 03 — Track Issue Status

Move an issue through its management stages.

![Delivery Exception Status](src/image%20(3).png)

*Status tracking from New to Under Review and Resolved.*

### 04 — Record the Resolution

Require a resolution note before marking an issue as resolved.

![Delivery Exception Resolution](src/image%20(4).png)

*Resolution notes provide a record of how the delivery problem was handled.*

## 5. Business Rules Implemented

| Rule | System Behavior |
|---|---|
| Delivery Selection | A delivery record is required |
| Customer Information | Automatically linked to the selected delivery |
| Employee Assignment | Defaults to the current user |
| Issue Priority | Required when creating an exception |
| Resolution | Cannot resolve without a resolution note |
| Status | Updated through workflow actions |

## 6. What I Learned

- Creating custom Odoo models using Python.
- Connecting custom records to existing Odoo models.
- Using Many2one and related fields.
- Building list and form views using XML.
- Configuring model access permissions.
- Implementing business rules and workflow actions.
- Using Docker Compose to run Odoo and PostgreSQL.

**Key observation:** A business problem can be translated into structured records, responsibilities, and rules inside an ERP system.

## 7. Tools & Technologies

| Category | Technology |
|---|---|
| ERP | Odoo Community 19 |
| Programming | Python |
| Views | XML |
| Database | PostgreSQL 15 |
| Environment | Docker Compose |
| Development | GitHub Codespaces |
| Version Control | Git & GitHub |

## 8. Project Scope & Limitations

This is a self-directed learning project demonstrating a basic delivery issue management workflow.

**Implemented:**
- Custom Odoo module.
- Delivery and customer record relationships.
- Issue classification and priority.
- Employee assignment.
- Status workflow.
- Resolution note validation.

**Not yet implemented:**
- Automated email notifications.
- n8n integration.
- Customer-facing tracking portal.
- Advanced reporting and analytics.
- Automated escalation of overdue issues.

## 9. Future Improvements

- Connect Odoo to n8n for automated email notifications.
- Send alerts for urgent delivery exceptions.
- Add reminders for unresolved issues.
- Build a custom web portal for delivery tracking.
- Develop dashboards for delivery issue analysis.

## 10. Key Takeaway

Delivery problems cannot always be prevented, but they can be managed better.

This project explores how a custom ERP module can turn scattered delivery reports into organized, trackable, and accountable business records.

**Focus Areas:** Business Analysis | Odoo ERP | Python Development | Workflow Management | Systems Integration

---

## Demo Request 

If you'd like to see the system in action or walk through the architecture and workflows, feel free to reach out.

👉 **Message me for a live demo or system walkthrough.**

🌍 **[All Links & Socials](https://linktr.ee/projectRaven)**  
📧 project.raven2024@gmail.com

<p align="left">
  <a href="https://www.facebook.com/profile.php?id=61562294530876"><img src="https://img.shields.io/badge/Facebook-%231877F2.svg?logo=Facebook&logoColor=white" /></a>
  <a href="https://www.instagram.com/project.raven2024"><img src="https://img.shields.io/badge/Instagram-%23E4405F.svg?logo=Instagram&logoColor=white" /></a>
  <a href="https://www.linkedin.com/in/raven-klein-r-8705222b6"><img src="https://img.shields.io/badge/LinkedIn-%230077B5.svg?logo=linkedin&logoColor=white" /></a>
  <a href="https://www.tiktok.com/@project_raven2024"><img src="https://img.shields.io/badge/TikTok-%23000000.svg?logo=TikTok&logoColor=white" /></a>
  <a href="mailto:project.raven2024@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?logo=gmail&logoColor=white" /></a>
</p>
