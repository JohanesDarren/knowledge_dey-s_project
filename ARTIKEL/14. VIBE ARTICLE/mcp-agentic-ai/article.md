A Plain-Language Guide to How AI Assistants Connect to the Tools and Data They Need.

Most people know AI as a chat window: you ask a question, it writes an answer. A newer kind of AI, often called agentic AI, goes a step further. It can look things up, open files, check a calendar, or update a record, then decide what to do next based on what it found. To do that, the AI has to connect to many different apps, and every app speaks its own "language." The Model Context Protocol (MCP) gives all of them one shared way to talk. This guide explains what MCP is, how its parts fit together, and how it keeps an AI agent safe while it works.

![artikel Implementing the Model Context Protocol in Agentic AI Systems](/uploads/course-media/db9c83cb-1718-4c97-b140-44dc435eaa1d.jpg)

### 1. Why AI Agents Need a Common Plug

Think about phone chargers before USB-C. Every brand had a different cable, so a drawer full of chargers was normal. AI tools had the same problem. If a company wanted its AI assistant to work with a database, a calendar, and a file storage service, developers had to build a separate connection for each one. With five AI apps and ten tools, that could mean fifty custom connections to build and maintain.

MCP works like USB-C for AI. Anthropic released it as an open standard in late 2024, and anyone can use it for free. A tool only needs to be connected to MCP once. After that, any AI app that understands MCP can use it, whether the app is a coding editor, a desktop assistant, or a program running quietly on a server.

### 2. The Three Roles: Host, Client, and Server

MCP splits the work between three roles. A restaurant is a useful comparison.

**Host:** The AI app you actually use, such as a chat assistant or a coding editor. It is the restaurant. It holds the conversation with you and decides what is allowed.

**Client:** A small connector inside the host, one for each tool. It is the waiter, carrying orders to one specific kitchen station and bringing the results back.

**Server:** The program that gives access to one tool, such as a database or a calendar. It is the kitchen station. It prepares exactly what was ordered and nothing else.

> "An MCP server only knows the order it receives. It never reads your whole conversation, and it does not know why the AI asked for something."

This separation protects your privacy. A calendar server sees a request like "show me Tuesday's meetings," not the rest of what you told the AI. Servers can run on your own computer, for tools like local files, or on the internet, for shared services that need a login.

### 3. How an AI Agent Uses MCP, Step by Step

Every MCP session happens in two stages, so the AI never tries to use a tool it hasn't been introduced to.

**Stage 1: Introductions**
When the AI app connects to a server, they first exchange a short greeting to agree on what each side supports. The server then hands over a menu: a list of everything it can do, a plain description of each action, and the details it needs to perform it. For example, a calendar server might list "create event," which needs a title, a date, and a time. The AI reads this menu, so it knows its options without guessing.

**Stage 2: Doing the Work**
Now the AI can act. Say you ask it to book a meeting for Friday at 10. The AI picks "create event" from the menu and fills in the details. The host checks the request and asks for your approval if needed, then sends it to the server. The server books the meeting and reports back, and the AI uses that result to decide its next step, such as sending you a confirmation. If the server adds or removes an action later, it tells the host, and the AI gets an updated menu.

### 4. What Servers Can Offer, and How They Stay Safe

An MCP server can offer three kinds of things. Tools are actions the AI can take, like saving a record or searching a database. Resources are information the AI can read but not change, like a document or a spreadsheet. Prompts are ready-made instructions a user can pick for common jobs, like "summarize this report." A server can also ask the AI app to write something for it, or ask you for a missing detail in the middle of a task, such as which email address to use.

Safety comes from setting firm rules at the server instead of hoping the AI always behaves. A sensible design sends every change through the same official system the app already uses, rather than letting the AI edit the database directly, so the usual checks and activity logs still apply. Actions that delete something should require an extra "yes, I'm sure." Where possible, the AI should choose from fixed lists of options, and very large results should be trimmed so they don't overwhelm the AI's working memory.
