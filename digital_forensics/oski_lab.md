# Lab Investigation: Oski

| Metadata | Details |
| :--- | :--- |
| **Platform** | CyberDefenders |
| **Category** | Threat Intel |
| **Difficulty** | Easy |
| **Primary Tools Used** | `VirusTotal`, `ANY.RUN` |

---

## Incident Scenario & Objective

> **Scenario:** The accountant at the company received an email titled "Urgent New Order" from a client late in the afternoon. When he attempted to access the attached invoice, he discovered it contained false order information. Subsequently, the SIEM solution generated an alert regarding downloading a potentially malicious file. Upon initial investigation, it was found that the PPT file might be responsible for this download. Could you please conduct a detailed examination of this file?

---

## Lab Questions & Findings

### Q1 - Determining the creation time of the malware can provide insights into its origin. What was the time of malware creation?

The answer is 2022-09-28 17:40. This was found in screenshot 1. 

### Q2 - Identifying the command and control (C2) server that the malware communicates with can help trace back to the attacker. Which C2 server does the malware in the PPT file communicate with?

The answer is http://171.22.28.221/5c06c05b7b34e8e6.php as found in screenshot 2. This server was used by the malware to communicate with the operator and do malicious activity. 

### Q3 - Identifying the initial actions of the malware post-infection can provide insights into its primary objectives. What is the first library that the malware requests post-infection?

The answer is sqlite3.dll as shown in screenshot 3. 

.dll is short for Dynamic Link Library - a file that stores reusable code, data and resources for multiple programs to load and share while they are running. The SQlite is a database that is commonly used by web browsers to store information, like browsing data and saved credentials. This would be useful information for the malware, since it can steal user credentials. 

### Q4 - By examining the provided Recorded Future Triage report, what RC4 key is used by the malware to decrypt its base64-encoded string?

The answer is 5329514621441247975720749009, as shown in screenshot 4 after doing some wider research. 

RD4 is short for Rivest Cipher 4 - which is a symmetric stream cipher that encrypts and decrypt data one byte at a time. However, today, it's considered crytopgraphically broken and insecure so nobody uses it anymore. 

### Q5 - By examining the MITRE ATT&CK techniques displayed in the Any.run sandbox report, identify the main MITRE technique (not sub-techniques) the malware uses to steal the user’s password.

The answer is T1555 as shown in screenshot 5.

This technique falls under the Credential Access tactic in MITRE ATT&CK. It describes the collection of credentials from password storage locations, including those maintained by applications and web browsers.


### Q6 - By examining the child processes displayed in the Any.run sandbox report, which directory does the malware target for the deletion of all DLL files?

The answer is C:\ProgramData as shown in screenshot 6. 

The malware executes a command that targets DLL files within C:\ProgramData for deletion. This is part of its cleanup behaviour, removing files associated with its execution and reducing the evidence left behind.

### Q7 - Understanding the malware's behavior post-data exfiltration can give insights into its evasion techniques. By analyzing the child processes, after successfully exfiltrating the user's data, how many seconds does it take for the malware to self-delete?

It's 5 seconds, as shown in screenshot 7. 

The malware executes the Windows command timeout /t 5 before proceeding with its deletion commands. This introduces a five-second delay before the malicious executable and associated DLL files are removed.

## Verdict and incident recommendations 

### Verdict

The investigation identified the file as Stealc information-stealing malware. The malware targets browser-stored credentials, communicates with an external C2 server and attempts to remove evidence of its execution through DLL and executable deletion.

### Remediation Steps

1. Isolate the infected device to prevent further malicious activity and data exfiltration.
2. Block the C2 server using firewall and network security controls.
3. Reset compromised passwords and revoke active sessions.
4. Scan and investigate the endpoint to identify remaining malicious files and indicators of compromise.
5. Improve email security through attachment scanning and phishing awareness training.

## References + achievement link (if applicable)

https://en.wikipedia.org/wiki/Dynamic-link_library?googsrc=ai-uk 
https://learn.microsoft.com/en-us/windows-server/security/kerberos/detect-remediate-rc4-kerberos?googsrc=ai-uk 
https://cyberdefenders.org/blueteam-ctf-challenges/achievements/immy1482/oski/ 