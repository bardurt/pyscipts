# Faroese P-number Enumerator

A Python tool for validating the structure and checksum of Faroese personal identification numbers (P-tal).

# About

During 2025 and 2026, incidents involving unauthorized access to Faroese online banking highlighted the risks associated with exposed personal identification numbers (P-tal).

During my research, I came across Skygni 6 – Støðfrøði (Føroya Skúlabókagrunnur, 2010), a publicly available textbook that describes a structure for Faroese P-tal. Whether or not the structure described in the book accurately reflects the current system, the information can be used to narrow the possible number of combinations substantially.

This project explores that risk by implementing the described structure and modulo 11 checksum in Python.

For a known date of birth and gender, the described rules leave 500 possible serial-number combinations. Applying the birth-century restriction reduces this to 250. Applying the modulo 11 checksum reduces the expected number of candidates further, to approximately 23.

This demonstrates how publicly available information about an identifier's structure can substantially reduce the search space.

![P-tal structure as illustrated in Skygni 6 – Støðfrøði](images/skygn-ptal.png)

## P-tal Format

The Faroese Personal Identification Number (P-tal) consists of **9 digits** and follows this format:

```text
DDMMYYXXZ
```

| Digits | Description |
|---|---|
| DD | Day of birth |
| MM | Month of birth |
| YY | Last two digits of birth year |
| X (7th digit) | Century indicator |
| X (8th digit) | Serial number |
| Z (9th digit) | Check digit, which also indicates gender |

### Century Indicator

The 7th digit determines the possible birth century:

- `0–4`: Born in the 1900s.
- `5–9`: Born in the 1800s or 2000s.

### Gender Indicator

The final digit also indicates gender:

- **Odd:** Male.
- **Even:** Female.

## Checksum Validation

Each digit in the P-tal has an associated weight.

The weights, from the first to the ninth digit, are:

```text
3, 2, 7, 6, 5, 4, 3, 2, 1
```

To validate the checksum, multiply each digit by its corresponding weight and calculate the sum.

The P-tal passes the checksum validation if the resulting sum is divisible by 11 without a remainder.

### Mathematical Formula

For a P-tal consisting of digits \(d_1, d_2, \ldots, d_9\):

\[
S = 3d_1 + 2d_2 + 7d_3 + 6d_4 + 5d_5 + 4d_6 + 3d_7 + 2d_8 + d_9
\]

The validation condition is:

\[
S \bmod 11 = 0
\]

## Example

Consider the following example from Skygni 6 – Støðfrøði (2010):

```text
150110-556
```

The weighted calculation is:

| Digit | 1 | 5 | 0 | 1 | 1 | 0 | 5 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|---|
| Weight | 3 | 2 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
| Result | 3 | 10 | 0 | 6 | 5 | 0 | 15 | 10 | 6 |

The sum is:

\[
3+10+0+6+5+0+15+10+6=55
\]

Since:

\[
55 \bmod 11 = 0
\]

The checksum is valid.

## Validation Levels

The checker distinguishes between two types of validation:

1. **Structural validation:** Checks the nine-digit format and date of birth.
2. **Checksum validation:** Checks the modulo 11 checksum and verifies that the final digit has the expected parity for the specified gender.

Passing the mathematical checksum does not guarantee that a P-tal is officially assigned.

## How to Use

Run the script using Python 3:

```
python3 p-number-enumerator.py
```

The script will prompt you to enter a date of birth in DDMMYY format and a gender (m or f).


Example:
```
p-number % python3 p-number-enumerator.py
FAROESE P-TAL ENUMERATOR
Enter Date of Birth DDMMYY: DDMMYY
Enter Gender: m / f: m

--- P-TAL SEARCH ---
Testing 250 combinations
Valid P-tal: XXXXXXXXX
......

```
The script then enumerates the possible P-tal combinations using the structural and checksum rules described in the textbook.


# Putting it all together

The rule and script, when considered independently, do not produce information that can be treated as verified. The resulting list contains potential P-numbers, but we cannot establish whether these numbers are genuine or whether they have been assigned to individuals.

The next concern is whether these identifiers could be validated against the Faroe Islands' banking infrastructure. If a bank's systems allow an identifier to be submitted in a way that reveals whether it is valid or registered with that institution, this could create an account-enumeration risk.


## Let's try it out
**Note:** *for this test I am using my own info.*

Given a birthday (DDMMYY) and a gender m, lets run the script and test the list of p-number against some faroese bank.

![extracting p-numbers](images/case1_1.png)

From the list of numbers we will test them one by one, to see if we get access.

we navigate to login portal to login to the online banking platform. 

![extracting p-numbers](images/case1_2.png)


We start feeding the login form the list of p-numbers generated from our script. Many of them will not work, but that is okey, we have more.

![extracting p-numbers](images/case1_bank_login_fail.png)

And eventually I will hit a p-number that is valid and registerd at the bank, which then will ask the victim to login to their bank with their mobile device.

![extracting p-numbers](images/case1_4.png)


This might not seem like much, but we now have two valuable pieces of information: a valid P-number and confirmation that it is registered with a bank.

Humans are not alert 24/7. I do not necessarily need to act immediately. I can wait for a moment when my victim is most likely to let their guard down and initiate a login attempt.

In this scenario, time is on the attacker's side. I can wait, while the victim has no reason to expect an authentication request.


Moreover, I could potentially cause serious reputational damage to the bank.

Imagine what would happen if thousands of customers at Bank A suddenly started receiving unsolicited login or authentication requests.

What would customers think? How would the bank respond? How quickly would confidence in the institution deteriorate?

Even if no accounts were successfully compromised, the sheer scale of such an incident could create panic, overwhelm customer support, attract media attention and seriously damage the bank's reputation.

The damage would not necessarily come from accessing customer accounts. It could come from demonstrating that the bank's systems allow customer identifiers to be systematically verified and potentially abused at scale.


# Disclaimer

This test was not conducted using the personal information of any unsuspecting individual. My own personal information was used throughout the testing process.

This project is intended for educational and security-testing purposes. It does not access or verify records in the official Faroese population register.


