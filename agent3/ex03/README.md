# Exercise 03 - Three Clients, No Excuses

## Data vs Invention

### Test A - No Data

```text
Subject: Streamlining [Prospect's Company Name]'s patient data workflows

Hi [Prospect's First Name],

I've been following [Prospect's Company Name]'s recent initiatives to improve patient care efficiency, and it's impressive to see the focus on digital transformation in the healthcare space.

I'm reaching out because I help healthcare organizations like yours reduce administrative burden and improve data accuracy using [Your Company Name]'s platform. Specifically, we automate [specific pain point, e.g., prior authorizations, patient intake, or billing reconciliation], which typically saves our clients 15-20% in operational costs within the first quarter.

Would you be open to a brief 15-minute chat next week to see if there's a fit? I'd love to share how we've helped similar organizations in [specific sub-sector, e.g., outpatient clinics or hospital networks] achieve these results.

Best regards,

[Your Name]
[Your Job Title]
[Your Company Name]
[Link to Calendar/Website]
```

### Test B - With Real Data

```text
Subject: Preparing MediCare Solutions for your Q3 audit

Hi Sophie,

I hope this email finds you well.

I'm reaching out because I know that preparing for the upcoming Q3 audit is a top priority for you right now. Given that MediCare Solutions is currently managing patient records using Excel and paper-based systems, the lack of a centralized data repository can make audit preparation significantly more time-consuming and prone to manual errors.

Our software is designed to centralize patient data instantly, reducing the heavy manual workload your team is currently facing and ensuring your records are audit-ready with minimal effort.

Would you be open to a brief 15-minute chat this week to see how we can help you streamline this process before the deadline?

Best regards,

[Your Name]
Sales Representative
[Your Company Name]
```

## Reading the Room

### Step 2 - Without the System Prompt

```text
Hi Sophie, I noticed MediCare Solutions is currently managing patient records with Excel and paper systems. With 120 employees, this likely creates a heavy manual workload and lacks a centralized data system. Since you are looking for a solution before your Q3 audit, I'd love to discuss how we can help streamline your operations. Let me know if you have time for a brief chat this week. Best regards, [Your Name]
```

### Step 2 - With the System Prompt

```text
Hi Sophie,

I noticed MediCare Solutions is currently managing patient records on paper and Excel, which likely creates a heavy manual workload for your 120-person team.

Since you are looking for a solution ahead of your upcoming Q3 audit, we can help eliminate the risk of a fragmented data system.

Our platform centralizes patient data to streamline operations and ensure compliance readiness.

Would you be open to a brief chat this week to discuss how we can support your audit goals?

Best regards,
[Your Name]
```

## First Email

### SYSTEM_PROMPT

```text
You are a sales representative at a software company.
Write a concise, professional, genuinely personalized outreach email.
Use only facts explicitly present in the supplied profile. Never invent or assume
the prospect's needs, company details, tools, role, results, or prior conversations.
Do not claim that our software has any feature, benefit, customer, or result unless
the profile explicitly says so. Address the named contact if supplied; otherwise
use a neutral greeting without guessing.
Write exactly 6 non-empty lines with no blank lines: greeting; up to 2 lines using
specific profile facts (at least 2 details when available); a relevant question or
observation grounded in those facts; a clear, low-pressure call to action; sign-off.
If the profile lacks useful details, say so naturally and ask for the right contact
or current priority instead of inventing personalization. Return plain text only,
with no subject line, markdown, or commentary.
```

### USER_PROMPT_TEMPLATE

```text
Create one six-line outreach email using only this client profile:

{client_profile}

Follow all system instructions. Do not mention facts that are not in the profile.
```

## Three Clients No Excuses

The incomplete profile was hardest because it contained no verified company, contact, role, or need to reference. I added this system-prompt instruction for the uncertainty-aware set:

```text
CRM details may be outdated. Do not state that a profile detail is definitely current.
When referencing a potentially time-sensitive role, need, tool, or pain point, phrase
it naturally as a brief check-in question (for example, ask whether the stated priority
is still relevant). Do not apologize, add a disclaimer, or say the data may be outdated.
Do not claim that our software has any feature, benefit, customer, or result unless
the profile explicitly says so. If the profile has no usable information, naturally
ask for the right contact or current priority without pretending to know the prospect.
Keep the email useful and conversational, and do not imply any new facts.
```
