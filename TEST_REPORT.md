# RAG-Based Dataset Chatbot – Test Report

## 1. Objective
To verify that the chatbot answers questions using only the provided college FAQ dataset and rejects unsupported questions.

## 2. Test Cases

| Test No. | Question | Expected Result |
|---|---|---|
| 1 | What courses are offered? | B.Tech courses information |
| 2 | What is the admission process? | Admission process details |
| 3 | What is the library timing? | 9 AM to 6 PM |
| 4 | Is hostel facility available? | Yes, hostel facilities are available |
| 5 | What is the attendance requirement? | 75 percent attendance |
| 6 | Are placement opportunities available? | Yes, placement opportunities are available |
| 7 | Is transportation available? | Yes, bus transportation is available |
| 8 | Are sports facilities available? | Yes, sports facilities are available |
| 9 | How can students contact the college? | Contact through official college email |
| 10 | What is the college fee structure? | I could not find this information in the provided dataset. |

## 3. Testing Result

| Test No. | Question | Actual Result | Status |
|---|---|---|---|
| 1 | What courses are offered? | The college offers B.Tech in CSE, ECE, EEE, Mechanical, and Civil Engineering. | PASS |
| 2 | What is the admission process? | Students can apply through the college admission portal and eligible entrance examinations. | PASS |
| 3 | What is the library timing? | The library is open from 9 AM to 6 PM on working days. | PASS |
| 4 | Is hostel facility available? | Yes, hostel facilities are available for boys and girls. | PASS |
| 5 | What is the attendance requirement? | Students must maintain at least 75 percent attendance. | PASS |
| 6 | Are placement opportunities available? | Yes, the college provides placement training and campus recruitment opportunities. | PASS |
| 7 | Is transportation available? | College bus transportation is available on selected routes. | PASS |
| 8 | Are sports facilities available? | Yes, students can use the sports ground and indoor sports facilities. | PASS |
| 9 | How can students contact the college? | Students can contact the college office through the official college email. | PASS |
| 10 | What is the college fee structure? | I could not find this information in the provided dataset. | PASS |

## 4. Conclusion

The chatbot retrieves relevant information from the college FAQ dataset and generates grounded answers using the retrieved context. When requested information is absent from the dataset (such as college fee details), it returns the fallback response without fabricating answers.