# PhD Proposal: An AI-Driven Integrated Framework for Phishing Detection and Network Intrusion Prevention in Enterprise Systems Using a Generalizable Hybrid CNN-LSTM Model

**Applicant:** Nicholas Hanks Osazuwa Okunwe
**Target Scholarship:** GTA PhD Scholarship, School of Computing, University of Kent - FN15COMPGR01
**Application ID:** T2611-16433 (also noted: T2612-7012)
**Proposed Supervisor:** Professor Shujun Li (S.J.Li@kent.ac.uk), Cyber Security Research Group
**Deadline:** 17 February 2027

## 1. Abstract

Enterprise systems face two linked and growing threats: phishing attacks that deceive users into revealing credentials, and network intrusions that exploit open ports, weak firewall rules, and unpatched services. Existing defences treat these threats separately. Phishing filters focus on URLs and emails, while intrusion detection systems focus on network traffic. This separation creates gaps that attackers exploit, for example, a phishing email that delivers malware which then scans the internal network for open Telnet (23), FTP (21), SMB (445), and RDP (3389) ports.

This PhD proposes an AI-Driven Integrated Framework for Phishing Detection and Network Intrusion Prevention in Enterprise Systems using a generalizable hybrid CNN-LSTM model. The framework will combine phishing signals (URL structure, email content, domain behaviour) with network signals (traffic flow, port scanning, firewall logs) into one unified detection and prevention system. The hybrid model will use Convolutional Neural Networks (CNN) to extract local spatial patterns from URLs and packet features, and Long Short-Term Memory (LSTM) networks to capture sequential and temporal patterns in traffic and user behaviour. The goal is a system that detects new, unseen attacks with higher accuracy, lower false positives, and explainable decisions that enterprise security teams can trust and act on.

The research builds on my existing working prototype, Network Scanner & Firewall Checker (Python, Scapy, Nmap), which already discovers live hosts, scans for risky open ports, assesses firewall risk, and exports reports. This PhD will extend that prototype into a full AI-driven prevention framework.

## 2. Background and Motivation

Phishing remains the most common initial access vector for enterprise breaches. According to industry reports, over 80% of breaches involve a human element, often phishing. At the same time, network intrusions continue to succeed because of simple misconfigurations: an open SMB share, an exposed RDP service, or a firewall rule left open after testing. Small and medium enterprises are especially vulnerable because they lack dedicated Security Operations Centre (SOC) teams and rely on static, rule-based firewalls that cannot adapt to new attacks.

Current machine learning approaches have three limitations. First, most models are trained and tested on a single dataset and fail to generalise to new phishing campaigns or new intrusion techniques. Second, most models are black boxes: they give a score but do not explain why a URL or a host was flagged, so analysts cannot trust or validate the decision. Third, most research separates phishing from intrusion, so a model that is good at one task cannot use evidence from the other task to improve its decision.

This PhD addresses all three gaps by building one integrated, generalizable, and explainable framework.

## 3. Research Problem

The central problem is: How can we build a single AI framework that detects both phishing and network intrusion in enterprise systems, generalises to unseen attacks, and provides explainable, real-time prevention without overwhelming analysts with false positives?

## 4. Research Questions

1. How can a hybrid CNN-LSTM model detect phishing and network intrusion more accurately and more generalisably than single models (CNN only, LSTM only, Random Forest, XGBoost) across multiple datasets?
2. How can phishing signals and network intrusion signals be fused into one integrated framework so that evidence from one domain improves detection in the other?
3. How can the framework provide explainable, real-time prevention (why was this flagged, what firewall action should be taken) with a low false positive rate suitable for enterprise use?

## 5. Aims and Objectives

**Aim:** To design, build, and evaluate an integrated, generalizable, and explainable AI framework for phishing detection and network intrusion prevention in enterprise systems.

**Objectives:**
1. To systematically review phishing detection, intrusion detection, and hybrid deep learning methods, and identify gaps in generalisation and explainability.
2. To build a unified feature pipeline that extracts features from phishing URLs/emails and from network traffic/firewall logs.
3. To design and train a hybrid CNN-LSTM model and compare it against baseline models on multiple public datasets.
4. To integrate the model with a prevention engine that can suggest and, with human approval, apply firewall rules (block IP, close port, quarantine host).
5. To evaluate the framework in a lab enterprise testbed for accuracy, generalisation, false positive rate, latency, and analyst trust.
6. To publish two peer-reviewed papers and produce an open-source prototype for enterprise and teaching use.

## 6. Literature Review Summary

Prior work shows CNNs are effective for URL and payload pattern extraction because they capture local n-gram patterns, while LSTMs are effective for sequential traffic because they capture temporal dependencies. Hybrid CNN-LSTM models have shown promise in single tasks, but few studies apply them to both phishing and intrusion together, and even fewer test generalisation across datasets (for example, training on CIC-IDS2017 and testing on UNSW-NB15, or training on one phishing dataset and testing on another). Explainable AI methods such as SHAP and LIME have been used in security, but rarely integrated into a prevention workflow that suggests firewall actions. This PhD will fill these gaps.

## 7. Methodology

**Phase 1 - Year 1: Foundation and Data**
Literature review, dataset collection, and extension of my existing Network Scanner. Datasets will include: PhishTank / Phishing URL datasets, CIC-IDS2017, UNSW-NB15, and NSL-KDD for benchmarking. I will also collect labelled lab traffic using my Network Scanner to capture open-port and firewall behaviour. Ethics approval will be obtained for any human evaluation.

**Phase 2 - Year 2: Model Design and Integration**
Design the CNN-LSTM architecture: CNN layers for URL character-level and packet feature extraction, LSTM layers for sequential traffic and session behaviour, attention layer for feature weighting, and a fusion layer that combines phishing and intrusion scores. Train baselines (Random Forest, XGBoost, CNN-only, LSTM-only) for comparison. Build the prevention engine that maps model outputs to firewall actions, with a human-in-the-loop approval step for high-impact actions.

**Phase 3 - Year 3: Evaluation and Generalisation**
Cross-dataset evaluation: train on one dataset, test on unseen datasets to measure generalisation. Test in an enterprise lab testbed with simulated phishing campaigns and intrusion attempts (port scanning, brute force, SMB exploitation). Metrics: accuracy, precision, recall, F1-score, AUC, false positive rate, detection latency, and generalisation gap. Conduct a small user study with SOC analysts and IT staff to evaluate explainability and trust using SHAP explanations.

**Phase 4 - Year 3.5: Thesis and Dissemination**
Thesis writing, viva preparation, and submission of two papers: one on the hybrid model and generalisation, one on the integrated framework and explainability.

## 8. Expected Contributions

1. **A novel integrated framework** that unifies phishing and intrusion prevention, showing that fusion improves detection over separate systems.
2. **A generalizable hybrid CNN-LSTM model** with validated cross-dataset performance, reducing the failure of models on new attacks.
3. **An explainable prevention workflow** that links model decisions to firewall actions, making AI usable for enterprise analysts and non-expert IT staff.
4. **An open-source prototype** extending my Network Scanner, usable for teaching, SOC training, and small enterprise audits.
5. **Empirical evidence** on false positive reduction and analyst trust, useful for future usable security research.

## 9. Why University of Kent and Why GTA?

The Cyber Security Research Group at Kent has recognised expertise in usable security, intrusion detection, and AI for security, led by Professor Shujun Li. Kent's focus on practical, human-centred security aligns with my goal of building explainable systems that analysts can trust.

As a GTA, I will contribute directly to teaching. I have 17+ years teaching Computer Science, served as Head of Department, and hold a PGDE (Merit). I can teach networking, programming, databases, and security labs, mark coursework, and mentor students. The GTA training and Associate Fellowship (AFHEA) will further develop my teaching for a future academic career.

## 10. Applicant Qualifications

- **MSc Computer Science (Merit, 61.00%)** - Benson Idahosa University, 2017 - Taught in English. Research Project: 71 (A) - Design and Implementation of Postgraduate Student Result System. Supervisor: Prof. Kingsley Obahiagbon.
- **BSc Computer Science (Second Class Lower, GPA 2.72/5.0)** - University of Benin, 2006 - Taught in English.
- **PGDE (Merit, 2009)** - Teaching qualification.
- **17+ years teaching Computer Science**, former Head of Department.
- **Project:** Network Scanner & Firewall Checker - Python, Socket, Scapy, Nmap - Live host discovery, port scanning, service detection, firewall risk assessment, CSV export. GitHub: https://github.com/osazuwamiracle

## 11. Timeline

- **Year 1 (Months 1-12):** Literature review, datasets, extend Network Scanner, ethics, GTA training, first paper outline.
- **Year 2 (Months 13-24):** Build CNN-LSTM model, baselines, prevention engine, first experiments, conference paper submission.
- **Year 3 (Months 25-36):** Cross-dataset evaluation, enterprise testbed, user study, second paper submission.
- **Year 3.5 (Months 37-42):** Thesis writing, viva, final prototype release.

## 12. References

1. CIC-IDS2017 Dataset - Canadian Institute for Cybersecurity.
2. UNSW-NB15 Dataset - University of New South Wales.
3. PhishTank - Phishing URL Database.
4. Li, S. et al. - Cyber Security and Usable Security Research, University of Kent.
5. Additional references to be expanded in full thesis proposal.

## 13. Referees

1. **Prof. Frank I. Amadin** - Professor of Computer Science, Assistant Dean, Faculty of Computing, University of Benin - frankamadin@uniben.edu - Confirms teaching experience, PGDE, MSc Merit, and supports this PhD topic for Application ID T2611-16433.
2. **Prof. Kingsley Obahiagbon** - Dean, Faculty of Computing, Benson Idahosa University - kobahiagbon@biu.edu.ng - MSc Project Supervisor, confirms MSc Merit, research ability, and supports this PhD topic for Application ID T2611-16433.
