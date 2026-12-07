# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1. our application allows employees to ask questions through chat and Gemini helps generate the answers we have kept different tasks separate so the system is easier to manage and understand. [1] 

   We added an MCP server to connect our application with expense claim data the tool allows employees to check their own expense claims. [3a]

   We added an AI agent that can decide which tool to use based on the employees question we used LangGraph to connect the AI and tool steps so the system can perform tasks and then generate an answer. [3b]


2. We use RAG to search the finance handbook and find rules related to the users question we also check the rule ids to make sure we show only valid sources. [2]

   We added a guard that checks whether an employee is asking for someone elses claims if another employees ID is found, the request is refused before it reaches Gemini we also limit the agent to 4 AI calls to prevent unnecessary loops. [3b]

   We use evals to check whether our AI system gives the expected answers in different situations we added two receipt cases receipt normal and receipt hidden instruction to check automatic approval and whether suspicious receipts are sent for manager review.[6]


3. The AI cannot decide whose expense claims it can access we get the employee id directly from the system so employees can see only their own claims. [3a]
 
   We use LangGraphs StateGraph to manage the agents workflow it connects the model step and tool step and uses conditions to decide whether to call a tool again or finish the response [3b]

   The ai is only allowed to read the receipt not decide whether a claim should be approved we use python code to check the rules so even if a receipt says it is pre approved the system will not blindly trust it anything unclear is sent for manager review. [4]

   claims that cannot be approved automatically are sent to the manager for a decision we use signed links so nobody can change the decision and only the managers first click is recorded.[5]

   We use replay mode to run evals using previously recorded Gemini responses so we dont make new API calls or spend credits our eval report tracks task success hallucination rate cost and response time.[6]


4. If a Gemini request fails, we try it again up to 3 times if it still doesnt work we show a friendly error message instead of letting the application crash. [1]

   we limit the agent to a maximum of 4 AI calls for each message this prevents the agent from getting stuck in a loop and making unnecessary API calls which could increase the cost [3b]

   We use a set of (vendor, date) pairs to check for duplicate claims We build the set once from earlier claims so checking a new claim is quick we also compare dates properly to check the 30 day submission limit. [4]

   We use HMAC SHA256 to sign approval links and hmac.compare_digest to check their signatures safely we also use a conditional database UPDATE with status so that only the first decision is saved even if two clicks happen together.[5]

   We added two new cases in evals/scenarios.yaml to test normal receipts and receipts containing hidden instructions we also use GitHub Actions to run tests and evals automatically whenever we push code helping us catch problems early.[6]


5. We send the users question along with system instructions to gemini so it can generate a response We keep the API key safely in the .env file. [1]

   The claims tool gets the employee ID from the system, not from the users message this makes sure the AI cannot change the employee ID and access someone elses claims. [3a]

   We implemented the guard in guard.py and the agent in agent.py. We used LangGraph to manage the AI and tool calls added restrictions for accessing other employees claims and tested the implementation using pytest [3b]

   We implemented the decide_claim() function in claim_rules.py. it checks the meal limit the 30-day deadline and duplicate claims using FIN-001 FIN-003 and FIN-008 based on these checks it approves refuses or sends the claim for manager review. [4]

   We implemented four functions in links.py: sign() make_token() check_token() and record_decision() these handle link signing link verification and recording the managers decision while making sure a second click cannot change the first decision. [5]


6. We use embeddings cosine similarity and ChromaDB to find handbook rules that match the meaning of the users question even if the exact words are different. [2]


7. We track token usage and how long Gemini takes to respond. LangSmith helps us monitor API usage and cost. [1]


8. We added token tracking retry handling and error handling and tested everything using pytest. [1]

   We built the handbook search feature by splitting the handbook into individual rules and storing them in ChromaDB. We also added rule ID checking to make sure the sources are correct. [2]

   We created the `get_my_expense_claims` tool it uses the employee ID provided by the system and returns that employees claims with the newest ones first. [3a]

