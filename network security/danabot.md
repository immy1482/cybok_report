
# Lab Investigation: DanaBot

| Metadata | Details |
| :--- | :--- |
| **Platform** | CyberDefenders |
| **Category** | Network Forensics |
| **Difficulty** | Easy |
| **Primary Tools Used** | `Wireshark` `VirusTotal` `ANY.RUN` `Network Miner` |

---

## Incident Scenario & Objective

> **Scenario:** The SOC team has identified suspicious network activity indicating that a machine within the organisation has been compromised by DanaBot malware. The attack resulted in the exfiltration of sensitive company data. Your objective is to investigate the captured network traffic (PCAP), identify how the malware initially accessed the system, analyse its execution and persistence techniques, and extract important indicators of compromise (IOCs).

---

## Lab Questions & Findings

### Q1 - Which IP address was used by the attacker during the initial access?

The first thing upon opening Wireshark with this file that had caught my attention was this 62.173.142.148 address. It seemed quite unique to me, and furthermore seemed more unique when it was associated with a get/login.php request. So, when I inputted it into Cyberdefenders, it was correct!

The answer to this question is 62.173.142.148, as shown in screenshot 1. 

An Indicator of Compromise (IOC) is a piece of information that may indicate a system or network has been compromised. Examples include malicious IP addresses, domains, file hashes and filenames.

In this investigation, the IP address 62.173.142.148, domain soundata.top and the hashes of the malicious files can all be used as IOCs. Security teams can use these indicators to search logs, identify other potentially infected devices and create detection rules.

### Q2 - What is the name of the malicious file used for initial access?

To identify the malicious file, I navigated to File → Export Objects → HTTP (as shown in screenshot 2). The strange file from before, login.php, was there, which had a content type of application/octet-stream. (As shown in screenshot 3)

I exported the file and examined it using the macOS Terminal file command 'file login.php'.

The output identified it as ASCII text containing very long lines (5558 bytes), with no line terminators. Further inspection revealed heavily obfuscated JavaScript. This is shown in screenshot 4.

I then used a JavaScript deobfuscator to examine its functionality. The deobfuscated script revealed that it downloads resources.dll from soundata.top, saves it under a randomly generated filename and executes it using rundll32.exe. It also attempts to delete itself after execution. This is shown in screenshot 5. 

Finally, examining the HTTP stream revealed that the original attachment was named allegato_708.js, despite being requested through the /login.php URL - as shown in screenshot 6. 

Answer: allegato_708.js

Obfuscation is a technique used to make code difficult to understand by changing its appearance without necessarily changing its functionality. This can involve renaming variables, encoding strings or rearranging code.

Malware authors commonly use obfuscation to make malicious scripts harder for security analysts and antivirus software to identify. In this investigation, the JavaScript contained randomly generated variable names and encoded-looking strings. A deobfuscator helped reveal its actual functionality.

MITRE ATT&CK categorises this technique under T1027 - Obfuscated Files or Information.


### Q3 - What is the SHA-256 hash of the malicious file used for initial access?

Very simply, since I had done this previously in a lab for this module, I made a hash for the file using sha256sum - this would work since I haven't edited the file in any manner, so it would match the one that is on Cyberdefenders. This is shown in screenshot 7. 

The answer for this is 847b4ad90b1daba2d9117a8e05776f3f902dda593fb1252289538acf476c4268.

SHA-256 produces a 256-bit hash, usually represented by 64 hexadecimal characters. Even a small change to a file will generally produce a completely different hash.

Hashing is particularly useful in digital forensics because it helps verify the integrity of evidence and identify known malicious files. For example, investigators can compare the hash of an acquired file against a known malware sample to determine whether they are identical.


### Q4 - Which process was used to execute the malicious file?

Going back to the Deobfuscator, it's clear from the javascript code that it is a .exe called WScript. This is the process used to execute the malicious file!

Script execution is a common technique used by malware because scripting engines can execute commands and interact with the operating system without requiring a traditional compiled executable.

Windows Script Host allows JavaScript and VBScript files to run through wscript.exe or cscript.exe. Attackers can abuse these legitimate Windows components to execute malicious scripts, download additional payloads and modify files.

This is an example of how attackers can misuse legitimate system functionality to carry out malicious activity.

### Q5 - What is the file extension of the second malicious file utilized by the attacker?

Again, going back, it's a .dll file called resources.dll. 

A second-stage payload is an additional malicious file downloaded or executed after the initial malware has gained access to a system.

Attackers often use multiple stages to separate the initial infection from the main malicious functionality. This can make investigations more difficult because the first file may only be responsible for downloading and launching another payload.

In this investigation, allegato_708.js acted as the downloader, while resources.dll was the second-stage payload.

### Q6 - What is the MD5 hash of the second malicious file?

Since we know the second file, we can go right back to the HTTP objects and export the resources.dll, as shown in screenshot 9.

Then, we use the md5 command in ther terminal to find the md5 (as shown in screenshot 10, but don't mind it's called 'e.dll', it wouldn't let me save it as resources.)

e758e07113016aca55d9eda2b0ffeebe is the md5!

MD5 is a cryptographic hashing algorithm that produces a 128-bit hash, usually represented by 32 hexadecimal characters.

Like SHA-256, it can be used to identify files and compare samples during malware investigations. However, MD5 has known collision vulnerabilities, meaning different files can potentially produce the same hash. Therefore, it should not be relied upon for security-sensitive integrity verification.

In digital forensics, MD5 is still encountered when examining older investigations and malware databases. SHA-256 is generally preferred for stronger integrity verification.

---

## Verdict and incident recommendations

### Verdict

The investigation identified a malicious JavaScript file, `allegato_708.js`, delivered through HTTP using the `/login.php` request. The script was obfuscated to conceal its functionality and acted as a downloader for a second-stage payload, `resources.dll`.

The payload was downloaded from `soundata.top`, saved under a randomly generated filename and executed using `rundll32.exe`. The original script also attempted to delete itself after execution.

The findings demonstrate a multi-stage malware infection involving obfuscated JavaScript and a malicious DLL. The identified IP address, domain and file hashes provide useful indicators of compromise (IOCs) for further investigation and detection.

### Remediation Steps

1. Disconnect affected devices from the network to prevent further malicious activity and potential data exfiltration.
2. Block the identified IP address (`62.173.142.148`), domain (`soundata.top`) and known malicious file hashes using network and endpoint security tools.
3. Identify and remove malicious scripts, DLLs and any additional malware or persistence mechanisms discovered during the investigation.
4. Rebuild or reimage compromised machines using clean backups and ensure operating systems and software are fully updated.
5. Reset passwords and review potentially compromised credentials, particularly accounts with administrative privileges.
6. Continue monitoring for suspicious connections, unexpected DLL execution and further attempts to contact the identified malicious infrastructure.



---

## References + achievement link (if applicable)

https://attack.mitre.org/techniques/T1027/
https://learn.microsoft.com/en-us/windows/win32/com/using-com-objects-in-windows-script-host 
https://www.rfc-editor.org/info/rfc6151/ 
https://cyberdefenders.org/blueteam-ctf-challenges/achievements/immy1482/danabot/ 
