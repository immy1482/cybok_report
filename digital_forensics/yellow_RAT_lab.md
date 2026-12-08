# Lab Investigation: Yellow Rat

| Metadata | Details |
| :--- | :--- |
| **Platform** | Cyberdefenders |
| **Category** | Threat Intel |
| **Difficulty** | Easy |
| **Primary Tools Used** | `VirusTotal`, `Red Canary` |

---

## Incident Scenario & Objective

> **Scenario:** During a regular IT security check at GlobalTech Industries, abnormal network traffic was detected from multiple workstations. Upon initial investigation, it was discovered that certain employees' search queries were being redirected to unfamiliar websites. This discovery raised concerns and prompted a more thorough investigation. Your task is to investigate this incident and gather as much information as possible.

---

## Lab Questions & Findings

### Q1 -  What name does Red Canary use for the threat cluster associated with the SHA256 in hash.txt? Submit the name used in its technical analysis, without adding a malware-type suffix.

Red Canary is a cybersecurity company that provides Managed Detection Response services. They monitor and analyse endpoints, users and network activity in search for threatening behaviours, patterns and signatures. 

The other name that Red Canary uses for this threat (since it shares the same hash) is Yellow Cockatoo, as shown in screenshot 1. 

Red Canary says that Yellow Cockatoo is an activity cluster involving search engine poisoning (which means it redirects search engine queries to another website to cause harm) to trick users into installing a .net RST with capabilities to steal information. It's name is dependent on the victim's search query - e.g. if they search 'search-query' then the executable would be named 'search-query.exe' 

### Q2 - As part of our incident response, knowing the malware's common filenames can help us scan other workstations for potential infection. What is the common filename associated with this malware? (Use VirusTotal)

As shown in screenshot 2, the common filename associated with Yellow Rat is clearly displayed in VirusTotal - '111bc461-1ca8-43c6-97ed-911e0e69fdf8.dll'. 

### Q3 - Determining a malware sample's compilation timestamp can reveal insights into its development and deployment timeline. What compilation timestamp does VirusTotal show for this malware sample?

As shown in screenshot 3, the creation timestamp is 2020-09-24 18:26 UTC.

On that day, David Attenborough breaks Jennifer Aniston's record as the fastest person to reach 1 million followers on Instagram! 

... In case you forgot about that. 

### Q4 - Understanding when the broader cybersecurity community first identified the malware could help determine how long the malware might have been in the environment before detection. When was the malware first submitted to VirusTotal?

Using the same screenshot as before, it seems that the cybersecurity community found this threat at the timestamp 2020-10-15 02:47. 

On this day, the goverment banned public gatherings thanks to Covid! 

### Q5 - To completely eradicate the threat from Industries' systems, we need to identify all components dropped by the malware. What is the name of the .dat file that the malware dropped in the AppData folder?

The name of the file is solarmarker.dat. Shown in screenshot 4!

A dat file (short for data) is a generic data file that stores information used by a specific program or system. It can hold plain text, binary code, settings, media, anything! That's what makes it quite unique, since it doesn't say what is inside of it like other file extensions do. Which is probably why it is quite dangerous too, since you have no idea what it is in it before opening it up.

### Q6 - It is crucial to identify the C2 servers with which the malware communicates to block its communication and prevent further data exfiltration. What is the C2 server that the malware is communicating with?

The last screenshot shows the server name, which is https://gogohid.com. This was found on the same report as the first question used in, in the appendix. 

## Verdict and incident recommendations 

### Verdict

The investigation identified a Yellow Cockatoo/Yellow Rat malware infection involving search engine redirects, information-stealing capabilities and communication with a C2 server. The findings indicate a potential compromise of employee workstations and the risk of sensitive data exposure.

### Remediation Steps

1. Isolate infected workstations from the network to prevent further spread.
2. Quarantine and remove identified malware files, including solarmarker.dat and the associated DLL.
3. Block access to the C2 domain gogohid.com across network security controls.
4. Scan all workstations for related malware indicators and suspicious activity.
5. Reset potentially compromised employee credentials and review account activity.
6. Monitor network traffic for further suspicious connections or search engine redirects.

## References + achievement link (if applicable)

https://www.cybersecurityintelligence.com/red-canary-3781.html 
https://www.zscaler.com/blogs/product-insights/yellow-cockatoo 
https://learn.microsoft.com/en-us/answers/questions/5636673/opening-dat-files?googsrc=ai-uk 
https://cyberdefenders.org/blueteam-ctf-challenges/achievements/immy1482/yellow-rat/ 
