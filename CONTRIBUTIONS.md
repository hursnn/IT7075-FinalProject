# Team Contributions

## Contribution Summary

| Task | Partner A — Seakyung Hur | Partner B — Alyse Robinson |
| --- | --- | --- |
| Lab environment setup | ✓ | ✓ |
| Service security analysis and scans | ✓ |  |
| Web application security analysis and scans |  | ✓ |
| Service-side MCP evidence tools | ✓ |  |
| Web-side MCP scanning tools |  | ✓ |
| Stage 1 – Chain analysis | ✓ | ✓ |
| Stage 2 – RAG analysis | ✓ | ✓ |
| Stage 3 – Individual MCP implementation | ✓ | ✓ |
| Service knowledge base expansion | ✓ |  |
| Web knowledge base expansion |  | ✓ |
| Scope restrictions and human approval | ✓ | ✓ |
| Service-side audit logging | ✓ |  |
| Six shared authorization tests |  | ✓ |
| Combined hosted model vs. API comparison |  | ✓ |
| Live integrated MCP agent |  |  |
| Combined findings and coverage tables | ✓ |  |
| Chain vs. RAG vs. MCP comparison | ✓ |  |
| Service-side results and screenshots | ✓ |  |
| Web-side results and model comparison files |  | ✓ |
| Partner A report section | ✓ |  |
| Partner B report section |  | ✓ |
| Shared guardrail and model comparison write-up |  | ✓ |
| Final team report writing and formatting | ✓ |  |
| CONTRIBUTIONS.md preparation | ✓ |  |
| GitHub repository and results folder organization | ✓ |  |
| Partner A video recording | ✓ |  |
| Partner B video recording |  |  |
| Video editing and combination | ✓ |  |
| Final submission | ✓ |  |

## Scanner Functions and Authors

The Metasploit modules below are conceptual comparisons, not modules executed by the team.

| Function | Author | Related Metasploit module | Actual implementation |
|---|---|---|---|
| `service_version_evidence()` | Seakyung Hur | [FTP Version Scanner](https://www.rapid7.com/db/modules/auxiliary/scanner/ftp/ftp_version/) | Reads saved Nmap service-version results covering multiple services. |
| `ftp_configuration_evidence()` | Seakyung Hur | [Anonymous FTP Access Detection](https://www.rapid7.com/db/modules/auxiliary/scanner/ftp/anonymous/) | Reads saved FTP configuration evidence; does not perform a live anonymous login. |
| `smb_configuration_evidence()` | Seakyung Hur | [SMB Share Enumeration](https://www.rapid7.com/db/modules/auxiliary/scanner/smb/smb_enumshares/) | Reads saved SMB configuration evidence; does not perform live remote share enumeration. |
| `scan_security_headers(target)` | Alyse Robinson | [HTTP Header Scanner](https://www.rapid7.com/db/modules/auxiliary/scanner/http/http_header/) | Checks HTTP response headers against expected security headers. |
| `scan_cors(target)` | Alyse Robinson | [HTTP Header Scanner](https://www.rapid7.com/db/modules/auxiliary/scanner/http/http_header/) | Checks the Access-Control-Allow-Origin response header. |
| `scan_transport(target)` | Alyse Robinson | [HTTP Header Scanner](https://www.rapid7.com/db/modules/auxiliary/scanner/http/http_header/) | Checks cleartext HTTP availability and HSTS; does not enumerate TLS ciphers. |

Partner A also implemented `security_guidance()`, a read-only knowledge base lookup, not a scanner.


## Partner A (Seakyung Hur) – Reflection

This project was challenging for me, especially when setting up the lab and working with MCP tools. I spent a lot of time troubleshooting errors, testing the code, and checking whether the results were correct. Before this project, I did not realize how easily AI could make assumptions about security issues without enough evidence. After comparing the Chain and RAG approaches, I learned that providing relevant information to the model can improve its responses, but it does not solve every problem. I still needed to review the original scan results myself. I also learned why human approval is important when using AI for security tasks. Even if an AI agent can perform a task automatically, it should not be allowed to make every decision on its own. If I were to do this project again, I would organize my results from the beginning and spend more time testing the MCP tools. Although some parts of the project were difficult, I gained a better understanding of AI, cybersecurity, and the importance of using automation responsibly.

## Partner B (Alyse Robinson) – Reflection

Throughout this project, I learned a lot about how AI can be used in cybersecurity and how important it is to verify the information it provides. My part of the project focused on web application security, creating MCP scanning tools, and expanding the security knowledge base. One thing I found interesting was how adding more relevant information to the knowledge base improved retrieval coverage from 60% to 100%.

Comparing Qwen and GPT-4o-mini also helped me understand that a faster response does not necessarily mean a more accurate response. Both models made assumptions about certain security findings, which showed me why human oversight is still necessary. I also gained a better understanding of the importance of guardrails and how they can help prevent unauthorized actions.

There were a few technical challenges throughout this project, but working through them helped me become more comfortable with the tools and improve my troubleshooting skills. Overall, this project allowed me to apply what I learned throughout the semester in a hands-on environment and gave me a better understanding of how AI can be used as a supporting tool in cybersecurity.

## Signatures

Original typed signatures are preserved below. Both partners should review and confirm the revised contribution record and agreed split before submission.

| Partner | Full Name | Date |
| --- | --- | --- |
| Partner A | Seakyung Hur | 12/8/2026 |
| Partner B | ALYSE ROBINSON | 12/8/2026 |
