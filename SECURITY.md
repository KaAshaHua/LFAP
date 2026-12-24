# Security Policy

Thank you for taking the time to look after the security of LFAP. It is a small, personally maintained
research project, and reports made in good faith are genuinely appreciated.

## Supported versions

LFAP is at an early stage. Security fixes are provided for **the latest code on the `main` branch** only.
Older versions and the `develop` branch (work in progress) are not covered, so if you are affected, please
update to the latest `main` first.

| Version | Supported |
| --- | --- |
| Latest on `main` | Yes |
| Anything older, and `develop` | No |

## Reporting a vulnerability

Please **do not open a public issue** for a security problem, since that would expose it to everyone before
a fix exists.

Report it privately using GitHub's private vulnerability reporting:

1. Go to the [Security tab](https://github.com/KaAshaHua/LFAP/security) of this repository.
2. Choose **Report a vulnerability**, or use
   [this direct link](https://github.com/KaAshaHua/LFAP/security/advisories/new).
3. Describe the problem.

A useful report includes:

- what the problem is and which part of LFAP it affects
- the steps or a minimal example to reproduce it
- the version or commit, your Python version, and your operating system
- the impact you think it has, if you can tell

## What to expect

LFAP is maintained in spare time, so I can't promise a fixed schedule. What I can say honestly:

- I read every report and will respond. I aim to reply **within about 7 days**, though it can take longer
  depending on my availability and on how many reports and issues are waiting.
- If the report is valid, I will work on a fix and keep you updated in the private report as things move.
- Once a fix is released, we can agree on when to disclose the details publicly. Credit is given if you
  would like it.

Please give me a reasonable amount of time to respond and fix the problem before you share it publicly.
Thank you for your patience.

## Scope

In scope: security problems in the code in this repository, for example unsafe handling of files, such as
loading untrusted pickled models or datasets, command injection through the CLI, or leaking private data.

Out of scope:

- **The attacks that this project studies.** Label flipping is the subject of the research, so the fact that
  it can degrade a model is intended behavior, not a vulnerability.
- Weaknesses of scikit-learn, Python, or the operating system themselves
- Changes you made in your own copy or fork
- Reports with no demonstrated security impact. These are welcome as regular
  [issues](https://github.com/KaAshaHua/LFAP/issues) instead.

## Responsible use

LFAP is for research, education, and defense. Please use it only on data and models you own or have clear
permission to test. Do not use it to tamper with systems that belong to other people.