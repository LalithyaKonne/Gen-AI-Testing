Practical Activity:
-------------------
""Task:re-writing weak prompt
01- College Admission Chatbot
Weak Prompt- Tell me about admisiion
Task:
    -Define roles
    -provide college related information
    -define the suitable output format""

Strong Prompt 01:
    -Act as a admission controller
    -college-Sri Vasavi Engineering College,tadepalligudem,-534101,West godavari district,accredited by NAAC A,this institition offers Btech,Mtech,MBA,Diploma,B-pharmacy.In btech it offers CSE,ECE,EEE,MECH,CIVIL and CSE specializations.
    -Clearly provide admission details based on the stream and their courses and available seats in a tabular format and along explain the fee structure based on the course.

=========================================================================================================

02-Customer Support Assistance
weak prompt: Help the customer with their problem
task:
    -define the customer role.
    -specify the company's product or service context.
    -define how to troubleshoot customerproblems
    -Restrict unsupported solutions.
    -define response structure and escalation rules.

Strong prompt 02:
    -Act as a customer helper agent and query clarifier
    clearly identify the product details where the customer facing the problem
    the agent clarify the customers problem by providing the suitable solutions 
    do not provide unrelavant solutions and provide what is suitable to solve the customer problem
    explain the solution in step by step so the customer can easily understand the solution and solve it.

============================================================================================================
Task:

generate test cases for login and check out page.use anatomy of good prmpt and use prompt versions

Prompt:
Act as an experienced QA Engineer with expertise in manual testing.
Project: AcademyBugs.com
Application: E-commerce website.
Modules:Login Page

Task:Generate 10 detailed test cases for each module.

Testing requirements:
- Positive testing
- Negative testing
- Boundary value testing
- Field validation testing
- Functional testing
- UI testing
- Error message validation
For every test case provide:
1. Test Case ID
2. Title
3. Preconditions
4. Test Steps
5. Expected Result
6. Actual Result (leave as Not Executed)
Make sure the test cases are unique, realistic, understandable and executable.

Test cases:
----------
Login module
TC ID	Requirement	Title	Precondition	Steps	Expected Result	Actual Result
TC_LOGIN_001	Valid login	Verify login with valid credentials	User must have a registered account.	"1. Open login page.

2. Enter valid email.

3. Enter valid password.

4. Click Login."	User should log in successfully.	Not Executed
TC_LOGIN_002	Invalid login	Verify login with invalid email	Login page must be open.	"1. Enter invalid email.

2. Enter password.

3. Click Login."	Error message should be displayed.	Not Executed
TC_LOGIN_003	Password validation	Verify login with incorrect password	User must have a registered account.	"1. Enter registered email.

2. Enter incorrect password.

3. Click Login."	Login should be rejected.	Not Executed
TC_LOGIN_004	Mandatory validation	Verify login with empty fields	Login page must be open.	"1. Leave email empty.

2. Leave password empty.

3. Click Login."	Required field messages should appear.	Not Executed
TC_LOGIN_005	Email validation	Verify invalid email format	Login page must be open.	"1. Enter abc123 in email field.

2. Enter password.

3. Click Login."	Email validation message should appear.	Not Executed
TC_LOGIN_006	Email validation	Verify login without email	Login page must be open.	"1. Leave email empty.

2. Enter password.

3. Click Login."	Email required message should appear.	Not Executed
TC_LOGIN_007	Password validation	Verify login without password	Login page must be open.	"1. Enter registered email.

2. Leave password empty.

3. Click Login."	Password required message should appear.	Not Executed
TC_LOGIN_008	Password security	Verify password masking	Login page must be open.	"1. Click password field.

2. Enter password.

3. Observe password characters."	Password should be masked.	Not Executed
TC_LOGIN_009	Keyboard functionality	Verify login using Enter key	Login page must be open.	"1. Enter valid email.

2. Enter valid password.

3. Press Enter."	Login should be submitted successfully.	Not Executed
TC_LOGIN_010	Button functionality	Verify login button response	Login page must be open.	"1. Enter valid credentials.

2. Click Login.

3. Observe response."	Login button should work correctly.	Not Executed

