# Fingerprints - P2-B (i) Number systems, probability

### P2-Q057
- Gist: Six-digit cyclic number ABCDEF (142857): digit sum
- Level: L4
- Match: M1 | Evidence: Verified
- Answer (derived; key not in the paper file): 27 (ABCDEF = 142857)
- Immediate source: rec.puzzles 'Circular number puzzle' (Google Groups): exact letter scheme ABCDEF*2=CDEFAB ... *6=DEFABC
- Upstream seed: Cyclic number 142857 (1/7 period); NCERT new-edition maths example 'चक्रीय संख्याओं का जादू' (chapter 'संख्याओं का संसार')
- Location: https://groups.google.com/g/rec.puzzles/c/M2lwbrAkwiQ
- Snippet: "ABCDEF * 2 = CDEFAB, ABCDEF * 3 = BCDEFA, ABCDEF * 4 = EFABCD, ABCDEF * 5 = FABCDE, ABCDEF * 6 = DEFABC"
- Transformation: Same letter equations; adds 'sum of digits' ask with options
- Other leads: NCERT seed to check: new NCERT Maths (Ganita Prakash) chapter 'संख्याओं का संसार' box 'चक्रीय संख्याओं का जादू'; also Wikipedia '142857' | also in NCERT (M2): NCERT · गणित मंजरी भाग 1 (Ganita Manjari) · NCF-2023 · Class 9 · Hindi · Ch 3 'संख्याओं का संसार' · §3.6.2 'चक्रीय संख्याओं का जादू' · main-text · ncert/Class 9/Mathematics/ihmh1 - 03 - संख्याओं का संसार.md line 1580 (PDF page 21)

### P2-Q066
- Gist: Five-digit numbers from 1-5: divisible by 4 and digit sum odd: probability
- Level: L3
- Match: M2 | Evidence: Verified
- Answer (derived; key not in the paper file): 1/5
- Immediate source: Allen.in/Doubtnut 642539379; Shaalaa 350400; Testbook 5fa2336a...: 'five-digit number is formed by the digits 1, 2, 3, 4, 5 without repetition. Find the probability ... divisible by 4'
- Upstream seed: NCERT Exemplar Class 11 Maths 'Probability' (likely; Shaalaa lists it as question-bank)
- Location: https://allen.in/dn/qna/642539379
- Snippet: "A five-digit number is formed by the digit 1, 2, 3, 4, 5 without repetition. Find the probability that the number formed is divisible by …"
- Transformation: Adds a redundant condition 'sum of digits is odd' (always 15), answer unchanged
- Other leads: NCERT seed to check: Class 11 Maths Exemplar Ch 16 'Probability' | also in NCERT (M4): NCERT · गणित (Mathematics) · old/rationalised · Class 11 · Hindi · Ch 6 'क्रमचय और संचय' · उदाहरण 3 · worked-example · ncert/Class 11/Mathematics/khmh1 - 06 - क्रमचय और संचय.md line 170 (PDF page 4)

### P2-Q090
- Gist: Positional vs non-positional number systems
- Level: L2
- Match: M3 | Evidence: Verified
- Answer (derived; key not in the paper file): In positional systems, the value of a symbol depends on its position
- Immediate source: Prepp.in MCQ 'Which of the following is a non-positional number system?' (Roman); Tutorialspoint 'Positional Number System'
- Upstream seed: NCERT · Computer Science · Class 11 · English (kecs1) · Ch 2 'Encoding Schemes and Number System' · §2.2 · main-text
- Location: ncert/Class 11/Computer Science/kecs1 - 02 - Encoding Schemes and Number System.md line 836 (PDF page 5)
- Snippet: "Number systems are also called positional number system because the value of each symbol in a number depends upon its position within the number"
- Transformation: Same definition; MCQ asks the distinguishing property (positional vs non-positional)
- Other leads: before NCERT pass: M4/Probable: Computer fundamentals texts (P.K. Sinha 'Computer Fundamentals' Ch 'Number Systems')
- Search log: WebSearch: positional non-positional value of symbol depends on position MCQ -> Prepp, Tutorialspoint, Brainly, findtodaysnotes

### P2-Q098
- Gist: Three positive integers summing to 30: maximum product
- Level: L2
- Match: M3 | Evidence: Verified
- Answer (derived; key not in the paper file): 1000
- Immediate source: Brainly.com 35438663 'Find three positive numbers whose sum is 30 and whose product is maximum.'
- Upstream seed: NCERT · गणित · old/rationalised · Class 12 · Hindi · भाग 1 Ch 6 'अवकलज के अनुप्रयोग' · Exercise Q13 · exercise
- Location: ncert/Class 12/Mathematics/lhmh1 - 06 - अवकलज के अनुप्रयोग.md line 3173 (PDF page 31)
- Snippet: "ऐसी दो संख्याएँ ज्ञात कीजिए जिनका योग 24 है और जिनका गुणनफल उच्चतम हो।"
- Transformation: Two numbers sum 24 -> three positive integers sum 30; answer by equal split (AM-GM), 10x10x10 = 1000
- Other leads: NCERT seed to check: Class 12 Maths 'Application of Derivatives' maxima exercises (sum fixed, product max) | before NCERT pass: M2/Probable: Calculus/AM-GM maxima textbook exercise

### P2-Q100
- Gist: Highest digit 7: base at least 8
- Level: L2
- Match: M3 | Evidence: Verified
- Answer (derived; key not in the paper file): Base must be at least 8
- Immediate source: Testbook 'Types of Number System MCQ' page (rule: base strictly greater than largest digit); Sanfoundry-style 'maximum value of a single digit in an octal number system' MCQ
- Upstream seed: NCERT · Computer Science · Class 11 · English (kecs1) · Ch 2 'Encoding Schemes and Number System' · §2.2.3 Octal Number System · main-text
- Location: ncert/Class 11/Computer Science/kecs1 - 02 - Encoding Schemes and Number System.md line 1001 (PDF page 7); radix definition line 786 (PDF page 4)
- Snippet: "Octal number system is called base-8 system; the count of these literals is called the radix or base"
- Transformation: Inverse of 'octal digits are 0-7': highest digit 7 implies base >= 8
- Other leads: before NCERT pass: M4/Probable: Computer fundamentals / digital electronics number-system chapter | NCERT note: two's complement not needed for this paper-2 range
- Search log: WebSearch: base largest digit 7 base must be at least 8 MCQ -> Testbook number-system MCQ pages, study.com, cs-mcqs blog; no exact stem

