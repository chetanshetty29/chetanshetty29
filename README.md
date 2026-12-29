<img src="./assets/header.svg" width="100%" alt="Chetan Shetty · Aspiring software engineer. A backend saves the result of an order and reuses it on a matching retry.">

I’m **Chetan**, an aspiring software engineer building backend applications with **Python and FastAPI**. I like following a request from the first line of code to the database and figuring out what happens when something goes wrong.

One question that got me building was **what should an API do if an order succeeds, the response gets lost, and the client tries again?**

## Selected projects

<table>
<tr><td>
<h3><a href="https://github.com/chetanshetty29/fastapi-idempotency-kit">FastAPI Idempotency Kit ↗</a></h3>
<p><img alt="Python" src="https://img.shields.io/badge/Python-132b46?style=flat&amp;logo=python&amp;logoColor=79c6ff"> <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-11343c?style=flat&amp;logo=fastapi&amp;logoColor=5ce9d5"> <img alt="Redis" src="https://img.shields.io/badge/Redis-322239?style=flat&amp;logo=redis&amp;logoColor=ff8787"></p>
<p>I built this async Python library to coordinate duplicate requests. It can keep results in memory or share them across workers through Redis.</p>
<p>While a successful result is stored, a matching retry can reuse it. In the FastAPI example, changing the payload while reusing the key returns <code>409 Conflict</code>.</p>
<p><a href="https://github.com/chetanshetty29/fastapi-idempotency-kit/blob/main/examples/fastapi_redis_example.py">Read the FastAPI example</a> &nbsp; · &nbsp; <a href="https://github.com/chetanshetty29/fastapi-idempotency-kit#important-limitations-and-guarantees">See where retries can still fail</a></p>
</td></tr>
<tr><td>
<h3>FastAPI Calculator &nbsp; <sub>Private project</sub></h3>
<p>A small web calculator with a REST API. I separated the arithmetic from the routes, used Pydantic to validate inputs, and tested cases like division by zero with Pytest and HTTPX.</p>
</td></tr>
</table>

## Tools I’ve worked with

<img src="https://skillicons.dev/icons?i=python,fastapi,redis,docker,git,github,vscode&amp;theme=dark" alt="Python, FastAPI, Redis, Docker, Git, GitHub and VS Code" width="342">

I use Python, FastAPI and Pydantic to build REST APIs. I’ve also explored SQL databases, Redis and Docker, and I use Pytest and HTTPX to check how my APIs behave.

## What I’m exploring

- **Distributed systems and system design** · How do multiple workers coordinate when a request times out?
- **Database internals and cloud infrastructure** · What makes a backend reliable as traffic grows?
- **AI-powered applications** · How can a Python service check a model’s output before using it?

## GitHub activity

<img src="./assets/activity.svg" width="100%" alt="GitHub contributions and active days over the past year, plus languages by bytes across public projects, excluding forks and this profile.">

<img src="./assets/snake.svg" width="100%" alt="Animated snake following my GitHub contribution calendar.">

> **How I learn**
>
> Don't just learn how to build something. Understand why it works, where it breaks, and how to make it better.
