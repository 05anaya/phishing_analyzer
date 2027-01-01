# Phishing Susceptibility Analyzer
 
A phishing analyzer that detects the psychological persuasion triggers (urgency, authority, fear, and reward) in emails and explains why they work on people.
 
**Status:** in progress
 
## What it checks
 
**Psychological tricks**
 
| Trick | Why it works |
|---|---|
| Urgency | A short deadline creates panic, so people react before checking whether the email is real |
| Fear | People think they're about to lose something, so they do what the email says to protect it |
| Authority | The email pretends to be someone people trust or obey, so they don't question it |
| Reward | An exciting offer draws attention away from the warning signs |
 
**Technical signals**
 
- Replies that go to a different domain than the sender
- Links that show one address but open another
- Links that go to sites other than the sender's
 
## How it checks
 
1. **Reads the email.** It takes an `.eml` file and pulls out the sender, subject, reply-to address, body, and links.
2. **Looks for tricks.** It searches the sender, subject, and body for phrases linked to each trick, such as "act now" for urgency.
3. **Checks the technical signals.** It compares the sender's domain with the reply-to address, and each link's visible address with its real destination.
4. **Explains the result.** It lists the phrases it found, explains why each trick works, shows any warnings, and gives a risk level based on how many different tricks the email uses.
 
I'm also experimenting with two machine learning models, a decision tree and a TF-IDF text classifier, to compare with these rules.
 
## Tools
 
- **Python**
- **Python's `email` module** to read `.eml` files
- **BeautifulSoup** to clean up HTML and extract links
- **scikit-learn** for the machine learning experiments
