# Pronunciation guide (Gemini TTS)

The scripts in `scripts/` are clean English (also used for the PDF guides). At build time, `tools/build.py` applies `data/pronunciation.json` to the copy sent to Gemini only: case-sensitive whole-word replacements, longest first.

Conventions (proven in the AI News Digest feed):

- Letter-by-letter acronyms use periods: DNS → `D.N.S.`, MFA → `M.F.A.`, AI → `A.I.`
- Word-like acronyms are respelled: SQL → `sequel`, CISA → `sigh-suh`, SIEM → `sim`, SOC → `sock`, SASE → `sassy`
- Names are respelled where Gemini is likely to stumble: Natanz → `Nah-tahnz`, Kaseya → `Kuh-say-uh`
- Numbers, dates and money are written out in words in the scripts themselves
- Section breaks (`* * *`) become 1.6 s of silence; paragraphs get 0.55 s

To fix a mispronunciation: add or edit an entry in `data/pronunciation.json`, add the lecture number to `redo.txt`, and push. The QA report for each lecture is on the gh-pages branch at `qa/lectureNN.txt`.

| Written | Sent to Gemini |
|---|---|
| 2FA | two-factor |
| 3CX | three C.X. |
| Adel | Uh-dell |
| Adleman | Ad-ul-mun |
| AES | A.E.S. |
| AES-128 | A.E.S. one twenty-eight |
| AES-256 | A.E.S. two fifty-six |
| AI | A.I. |
| AIxCC | A.I.X.C.C. |
| Akamai | Ah-kuh-my |
| ALPHV | Alph-V |
| Andres Freund | Ahn-dress Froynd |
| Anthropic | An-throp-ick |
| API | A.P.I. |
| APIs | A.P.I.s |
| APT | A.P.T. |
| APTs | A.P.T.s |
| Arup | Ah-rup |
| ATLAS | Atlas |
| ATT&CK | Attack |
| BEC | B.E.C. |
| BGP | B.G.P. |
| BlackCat | Black Cat |
| Bletchley | Bletch-lee |
| C2 | C two |
| C2PA | C two-P.A. |
| CEO | C.E.O. |
| CEOs | C.E.O.s |
| CFO | C.F.O. |
| CIA | C.I.A. |
| Cialdini | Chal-dee-nee |
| CIS | C.I.S. |
| CISA | sigh-suh |
| CISO | sye-so |
| Cl0p | Clop |
| CMMC | C.M.M.C. |
| CNSA | C.N.S.A. |
| CNSA 2.0 | C.N.S.A. two point oh |
| Coalfire | Coal Fire |
| CREST | Crest |
| CrowdStrike | Crowd Strike |
| CRQC | C.R.Q.C. |
| CryptoLocker | Crypto Locker |
| CRYSTALS-Kyber | Crystals Kye-ber |
| CSF | C.S.F. |
| CSF 2.0 | C.S.F. two point oh |
| CTO | C.T.O. |
| CVE | C.V.E. |
| CVEs | C.V.E.s |
| CVSS | C.V.S.S. |
| DarkSide | Dark Side |
| DARPA | dar-puh |
| DBIR | D.B.I.R. |
| DDoS | dee-doss |
| DeMercurio | Dee-mer-cure-ee-oh |
| Diffie-Hellman | Diffie Hellman |
| Dilithium | Dye-lith-ee-um |
| DMARC | dee-mark |
| DNS | D.N.S. |
| DNSSEC | D.N.S. sec |
| DoS | doss |
| DSS | D.S.S. |
| e.g. | for example |
| E2EE | end-to-end encryption |
| ECC | E.C.C. |
| EchoLeak | Echo Leak |
| EDR | E.D.R. |
| EOL | end of life |
| Equifax | Equi-fax |
| EternalBlue | Eternal Blue |
| Executive Order 14412 | Executive Order fourteen four twelve |
| FBI | F.B.I. |
| FIDO | fye-doe |
| FIDO2 | fye-doe two |
| FireEye | Fire Eye |
| FTC | F.T.C. |
| GDPR | G.D.P.R. |
| Glasswing | Glass-wing |
| GRU | G.R.U. |
| GTG | G.T.G. |
| GTG-one-zero-zero-two | G.T.G. one zero zero two |
| HAWK | Hawk |
| HiddenLayer | Hidden Layer |
| HIPAA | hip-uh |
| HQC | H.Q.C. |
| HTTP | H.T.T.P. |
| HTTPS | H.T.T.P.S. |
| i.e. | that is |
| IAM | I.A.M. |
| IC3 | I.C. three |
| ICANN | eye-can |
| ICS | I.C.S. |
| ID | I.D. |
| IoC | I.O.C. |
| IOC | I.O.C. |
| IOCs | I.O.C.s |
| IoT | I.O.T. |
| IP | I.P. |
| IRS | I.R.S. |
| IT | I.T. |
| Ivanti | Eye-van-tee |
| Jia Tan | Jee-ah Tahn |
| Kaseya | Kuh-say-uh |
| Kerckhoffs | Kerk-hoffs |
| KEV | kev |
| Kyber | Kye-ber |
| LLM | L.L.M. |
| LLMs | L.L.M.s |
| LockBit | Lock Bit |
| Log4j | Log Four J |
| Log4Shell | Log Four Shell |
| LOLBins | lol-bins |
| M-26-15 | M twenty-six fifteen |
| Maersk | Mersk |
| Mandiant | Man-dye-ant |
| MCP | M.C.P. |
| MDR | M.D.R. |
| METR | Meter |
| MFA | M.F.A. |
| MGM | M.G.M. |
| Mirai | Mee-rye |
| MIT | M.I.T. |
| MITRE | Mighter |
| MITRE ATT&CK | Mighter Attack |
| ML-DSA | M.L.D.S.A. |
| ML-KEM | M.L. KEM |
| Mosca | Moss-kuh |
| MOVEit | Move It |
| MSP | M.S.P. |
| MSPs | M.S.P.s |
| MSSP | M.S.S.P. |
| Mythos | Mith-ose |
| Natanz | Nah-tahnz |
| NGFW | N.G.F.W. |
| NIST | nist |
| NIST IR 8547 | NIST report eighty-five forty-seven |
| nonce | nonss |
| NotPetya | Not Pet-ya |
| NSA | N.S.A. |
| OAuth | oh-auth |
| OFAC | oh-fack |
| OpenBSD | Open B.S.D. |
| OpenSSL | Open S.S.L. |
| OSCP | O.S.C.P. |
| OSINT | oh-sint |
| OT | O.T. |
| OWASP | Oh-wasp |
| PAM | pam |
| PCI | P.C.I. |
| PCI DSS | P.C.I. D.S.S. |
| PDF | P.D.F. |
| PII | P.I.I. |
| PIN | pin |
| PKI | P.K.I. |
| PLC | P.L.C. |
| PLCs | P.L.C.s |
| PQC | P.Q.C. |
| QR | Q.R. |
| Qubit | Kyoo-bit |
| qubit | kyoo-bit |
| qubits | kyoo-bits |
| RaaS | rass |
| RCE | R.C.E. |
| RDP | R.D.P. |
| REvil | R.E.vil |
| Rimasauskas | Rim-uh-sow-skus |
| Rivest | Rih-vest |
| RMF | R.M.F. |
| RPO | R.P.O. |
| RSA | R.S.A. |
| RTO | R.T.O. |
| SaaS | sass |
| SAML | sam-ul |
| SASE | sassy |
| SBOM | S-bomb |
| SCADA | skay-duh |
| SEC | S.E.C. |
| SHA-1 | shah one |
| SHA-2 | shah two |
| SHA-256 | shah two fifty-six |
| Shamir | Shah-meer |
| Shor's | Shore's |
| SIEM | sim |
| Siemens | See-mens |
| SIM | sim |
| SLH-DSA | S.L.H.D.S.A. |
| SMS | S.M.S. |
| SOAR | soar |
| SOC | sock |
| SOC 2 | sock two |
| SolarWinds | Solar Winds |
| Sophos | So-foss |
| Spring2026! | Spring twenty twenty-six exclamation point |
| SQL | sequel |
| SSH | S.S.H. |
| SSL | S.S.L. |
| SSO | S.S.O. |
| SVR | S.V.R. |
| TLS | T.L.S. |
| TNT | T.N.T. |
| TTPs | T.T.P.s |
| UK | U.K. |
| UnitedHealth | United Health |
| US | U.S. |
| USB | U.S.B. |
| vCISO | virtual sye-so |
| VIP | V.I.P. |
| VPN | V.P.N. |
| VPNs | V.P.N.s |
| vs. | versus |
| VSA | V.S.A. |
| WannaCry | Wanna Cry |
| Windows 10 | Windows ten |
| WPA3 | W.P.A. three |
| XBOW | X.B.ow |
| XDR | X.D.R. |
| XSS | X.S.S. |
| XZ | X.Z. |
| XZ Utils | X.Z. Utils |
| ZTNA | Z.T.N.A. |
