# Test runners — history

[All categories](../../README.md) · [Choose a tool](README.md)

Follow one test through the tools: add two prices and check the total. The check has hardly changed in 25 years. What changed is how much code surrounds it, what the runner says when it fails, and how long you wait for the answer.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                                   | Representative tools                       | What changed                                                     | What stayed hard                                             |
| -------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------- | ------------------------------------------------------------ |
| G1 · xUnit                                   | JUnit, unittest                            | Tests are programs that check themselves and report red or green | Classes, setup methods and special assertion calls           |
| G2 · Plain functions and described behaviour | pytest, RSpec, Mocha                       | A test reads like ordinary code or like a sentence               | Teams still assembled runner, assertions, mocks and coverage |
| G3 · Integrated runners                      | Jest                                       | One install brings everything, and runs files in parallel        | A second build pipeline just for tests                       |
| G4 · Toolchain runners                       | Vitest, node:test, bun test, cargo-nextest | The runner reuses the project’s own build and starts fast        | Keeping compatible with the older interfaces                 |
| Parallel · Browser tests                     | Selenium, Karma, Cypress, Playwright       | Tests drive a real browser                                       | Timing: pages change while the test looks at them            |

```mermaid
flowchart LR
  SUnit["Kent Beck’s Smalltalk framework"] -->|"adapted as"| JUnit
  JUnit -->|"inspired"| unittest
  unittest -->|"tests also run by"| pytest
  Jasmine -->|"first base of"| Jest
  Jest -->|"interface kept by"| Vitest
  Jest -->|"interface kept by"| BunTest["bun test"]
  WebDriver -->|"merged into"| Selenium
  Playwright -->|"drives browsers for"| Vitest
  Karma -->|"replaced as Angular’s default by"| Vitest
```

Edges are relationships the projects document. The sections below cite them.

## Tests that check themselves

Kent Beck had written a testing framework for Smalltalk. He and Erich Gamma [wrote JUnit](https://junit.org/junit4/faq.html) for Java on the same design: a test is a program that checks its own result, and a runner collects the failures. The [earliest version still listed on SourceForge](https://sourceforge.net/projects/junit/files/junit/), 3.4, is from December 2000; the project is older.

The design spread by imitation. Python’s unittest, originally PyUnit by Steve Purcell, was [inspired by JUnit and is an adaptation of Beck’s Smalltalk framework](https://docs.python.org/3/whatsnew/2.1.html) and joined the standard library in Python 2.1 in April 2001.

What became easier: a machine decided whether a test passed. What remained hard: a one-line check needed a class, a naming rule and a method such as `assertEquals`.

## Less ceremony

pytest grew out of dislike for that style. Its history describes work in 2004 on [offering plain assertions](https://docs.pytest.org/en/stable/history.html), and a project by Holger Krekel called “std” that criticised the “java-like style” of the standard library. It was renamed py that autumn, and the runner became py.test. It inspects a failed `assert` and shows the values. [Version 2.0.0](https://pypi.org/project/pytest/2.0.0/) became a package of its own in November 2010.

```python
# Before: unittest
import unittest
from shop import total

class TotalTest(unittest.TestCase):
    def test_adds_prices(self):
        self.assertEqual(total([2, 3]), 5)
```

```python
# After: pytest shows both sides when this fails
from shop import total

def test_adds_prices():
    assert total([2, 3]) == 5
```

Ruby and JavaScript chose sentences instead. [RSpec](https://rubygems.org/gems/rspec/versions) dates from 2005, and [Jasmine](https://github.com/jasmine/jasmine) and [Mocha](https://github.com/mochajs/mocha/tree/0.0.1-alpha1) brought `describe` and `it` to JavaScript. Mocha left the assertion library to the user.

What became easier: writing and reading tests. What remained hard: a JavaScript project now picked a runner, an assertion library, a mocking library, a coverage tool and a browser launcher, and connected them itself.

## Everything in one runner

Facebook [created Jest in 2011](https://engineering.fb.com/2022/05/11/open-source/jest-openjs-foundation/) when it rewrote its chat feature in JavaScript, and open-sourced it in 2014. The first version was [built on Jasmine and mocked every module automatically](https://web.archive.org/web/20140517021141/http://facebook.github.io/jest). Automatic mocking was [“by far the most confusing feature for new users”](https://jestjs.io/blog/2016/09/01/jest-15), and Jest 15 turned it off by default in September 2016, during a rebuild led by Christoph Nakazawa. [Snapshot testing](https://jestjs.io/blog/2016/07/27/jest-14) arrived in the same summer.

Meta [transferred Jest to the OpenJS Foundation](https://engineering.fb.com/2022/05/11/open-source/jest-openjs-foundation/) on 2022-05-11. Releases then slowed: the team wrote with [Jest 30 in June 2025](https://jestjs.io/blog/2025/06/04/jest-30) that “three years for a major release is too long”.

JUnit solved the same problem by splitting. [JUnit 5](https://docs.junit.org/5.0.0/user-guide/) separated the platform that launches tests from the interface for writing them, so other frameworks can run on the same platform.

What became easier: `npm install jest` was a complete setup. What remained hard: Jest transformed source files its own way, so the code under test was not built like the code in production.

## The runner joins the toolchain

Vitest [started in December 2021](https://github.com/vitest-dev/vitest/releases/tag/v0.0.1) from that complaint. Its documentation says that using Jest with Vite means [“two different pipelines to configure and maintain”](https://vitest.dev/guide/comparisons.html). Vitest reads the Vite configuration and keeps Jest’s familiar interface. [Vitest 4](https://vitest.dev/blog/vitest-4) made its Browser Mode stable in October 2025, and [Vitest 5](https://vitest.dev/blog/vitest-5) followed on 2026-09-03.

Runtimes added their own. Node.js introduced [`node:test`](https://nodejs.org/en/blog/release/v18.0.0) in April 2022 and [marked it stable](https://nodejs.org/en/blog/release/v20.0.0) a year later. Bun [shipped a Jest-compatible runner](https://bun.com/blog/bun-v1.0) with 1.0.

Rust always had `cargo test`, which runs a binary’s tests as threads in one process. [cargo-nextest](https://nexte.st/docs/design/why-process-per-test/) gives each test its own process, so a crash or a changed global affects only one test, and it [runs test binaries in parallel](https://nexte.st/docs/benchmarks/).

## Browser tests: a separate problem

Jason Huggins built the first Selenium [at ThoughtWorks in 2004](https://www.selenium.dev/history/) to test an internal application. It controlled the page with JavaScript from inside. Simon Stewart’s WebDriver controlled each browser from outside, and the two projects merged. The protocol became [a W3C Recommendation on 2018-06-05](https://www.w3.org/TR/webdriver1/).

Google’s [Testacular, soon renamed Karma](https://testing.googleblog.com/2012/11/testacular-spectacular-test-runner-for.html), ran unit tests in real browsers from 2012. It is now [deprecated](https://github.com/karma-runner/karma), and new Angular projects [use Vitest](https://angular.dev/guide/testing).

Cypress went back inside the browser, which makes debugging direct but brings [permanent trade-offs](https://docs.cypress.io/app/references/trade-offs): it cannot drive two browsers at once. Microsoft’s [Playwright](https://github.com/microsoft/playwright/releases/tag/v1.0.0), 1.0 on 2020-05-06, works from outside with Chromium, Firefox and WebKit, and [added its own runner](https://github.com/microsoft/playwright/releases/tag/v1.12.0) in June 2021. It now also includes [agents that plan, write and repair tests](https://playwright.dev/docs/test-agents).

What became easier: fast tests with the same build as the product. What remains hard: deciding what to test. When a tool can write a hundred tests, a passing suite says less about whether anyone thought about the behaviour.
