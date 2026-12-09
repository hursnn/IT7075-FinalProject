# Security Knowledge Base Sources

IT7075C – An AI Security Analyst for Your Own Lab

## 1. Instructor-provided course materials

- Module 8 CVE Knowledge Base (`cve_knowledge_base_original.md` in Partner A's archive).
- Original web security knowledge base (`web_security_kb.md` in Partner B's archive).
- Final project instructions, `docker-compose.yml`, and `verify_lab.py` (course-provided lab setup and verification materials).

## 2. Partner A – Additional service security guidance

| Source | Knowledge base topic |
|---|---|
| [MITRE CWE-319: Cleartext Transmission of Sensitive Information](https://cwe.mitre.org/data/definitions/319.html) | FTP and HTTP cleartext transmission |
| [MySQL Reference Manual](https://dev.mysql.com/doc/) | Database access control and least privilege |
| [PostgreSQL Documentation: Client Authentication](https://www.postgresql.org/docs/current/client-authentication.html) | Database client authentication |

The original service knowledge base names the following CVE records. They are included here for traceability to the course material, not as confirmed vulnerabilities in the lab.

| Topic | CVE record |
|---|---|
| vsftpd | [CVE-2011-2523](https://www.cve.org/CVERecord?id=CVE-2011-2523) |
| OpenSSH | [CVE-2018-15473](https://www.cve.org/CVERecord?id=CVE-2018-15473) |
| Apache HTTP Server | [CVE-2021-41773](https://www.cve.org/CVERecord?id=CVE-2021-41773) |
| Apache Log4j | [CVE-2021-44228](https://www.cve.org/CVERecord?id=CVE-2021-44228) |
| Samba | [CVE-2017-7494](https://www.cve.org/CVERecord?id=CVE-2017-7494) |
| Microsoft SMBv1 | [CVE-2017-0144](https://www.cve.org/CVERecord?id=CVE-2017-0144) |
| ProFTPD | [CVE-2015-3306](https://www.cve.org/CVERecord?id=CVE-2015-3306) |
| OpenSSL | [CVE-2014-0160](https://www.cve.org/CVERecord?id=CVE-2014-0160) |
| MySQL | [CVE-2012-2122](https://www.cve.org/CVERecord?id=CVE-2012-2122) |
| PHP-CGI | [CVE-2012-1823](https://www.cve.org/CVERecord?id=CVE-2012-1823) |

## 3. Partner B – Additional web security guidance

| Source | Knowledge base topic |
|---|---|
| [OWASP HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html) | Permissive wildcard CORS |
| [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | Missing Referrer-Policy |

Additional references named in the original course-provided web knowledge base:

- OWASP Secure Headers Project (HSTS and X-Content-Type-Options).
- OWASP XSS Prevention Cheat Sheet (CSP and XSS).
- OWASP Clickjacking Defense Cheat Sheet (X-Frame-Options).
- OWASP Testing Guide (Fingerprint Web Server and Review Webserver Metafiles).
- PHP supported versions and OWASP A06:2021 (outdated components).
- OWASP Transport Layer Security Cheat Sheet (cleartext HTTP).
- OWASP SQL Injection Prevention Cheat Sheet (SQL injection).
- OWASP Top 10 (2021), categories A02, A03, A05, and A06.

## 4. Evidence limitations

Open ports, service banners, and missing HTTP headers do not by themselves confirm exploitability, insecure authentication, or sensitive data exposure. Findings must be checked against the original scan evidence and the applicability of each reference. The CVE links above are an index of identifiers in the supplied knowledge base; they were not independently retrieved or validated for this compilation. General security guidance is not proof of a specific CVE.

## 5. Source provenance

This file consolidates the two original `SOURCES.md` files and references recorded in the knowledge bases supplied in `Partner_A_Submission.zip` and `Partner_B_Submission.zip`.
