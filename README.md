# HTML & CSS Lab (BCS554)

A collection of existing B.Tech web-development lab examples organized into 15 assignments. Despite the repository name, this collection is HTML/CSS coursework, not a MongoDB, Express, React or Node backend application.

## Run locally

```bash
git clone https://github.com/HackWithAS/Mern_Lab.git
cd Mern_Lab
```

Open any linked HTML example directly in a browser. For a loopback-only static
preview of relative links, stylesheets and local images, run from the cloned
folder (Python 3 is optional):

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/Assignment_01/index.html` and stop the server with
Ctrl+C when finished. Use a different port if 8000 is busy. No npm install or
database is required. The server exposes the folder contents to local clients;
do not bind it to a public interface or place private information in it.

The first two assignments include terminal-output guides; they are examples,
not proof of a newly executed command. Replace placeholder details with your
own only in your local copy. The assignment guides are retained as existing
coursework records; reference screenshots are not new browser test results.

## Assignment index

| # | Topic | Instructions | Existing examples |
|---|---|---|---|
| 1 | Git setup and first page | [Guide](Assignment_01/readme.md) | [index.html](Assignment_01/index.html) · [terminal-output.txt](Assignment_01/terminal-output.txt) |
| 2 | Pushing and cloning a repository | [Guide](Assignment_02/readme.md) | [terminaloutput.txt](Assignment_02/terminaloutput.txt) |
| 3 | Headings and text formatting | [Guide](Assignment_03/Readme.md) | [Headings.html](Assignment_03/Headings.html) · [first.html](Assignment_03/first.html) · [text-format.html](Assignment_03/text-format.html) |
| 4 | HTML attributes and page layout | [Guide](Assignment_04/readme.md) | [attendance-fixed.html](Assignment_04/attendance-fixed.html) · [attributes.html](Assignment_04/attributes.html) · [layout.html](Assignment_04/layout.html) |
| 5 | Links and local images | [Guide](Assignment_05/readme.md) | [home.html](Assignment_05/home.html) · [portfolio-image.html](Assignment_05/portfolio-image.html) · [portfolio.html](Assignment_05/portfolio.html) |
| 6 | Lists and descriptions | [Guide](Assignment_06/readme.md) | [canteen-menu.html](Assignment_06/canteen-menu.html) · [faq.html](Assignment_06/faq.html) · [shopping-list.html](Assignment_06/shopping-list.html) |
| 7 | About-me page | [Guide](Assignment_07/readme.md) | [about-me.html](Assignment_07/about-me.html) |
| 8 | Form fields and validation | [Guide](Assignment_08/readme.md) | [choices.html](Assignment_08/choices.html) · [signup-required.html](Assignment_08/signup-required.html) · [signup.html](Assignment_08/signup.html) |
| 9 | Tables and accessibility | [Guide](Assignment_09/readme.md) | [marks-accessible.html](Assignment_09/marks-accessible.html) · [marks-average.html](Assignment_09/marks-average.html) · [marks.html](Assignment_09/marks.html) |
| 10 | Inline, internal and external CSS | [Guide](Assignment_10/readme.md) | [inline-internal.html](Assignment_10/inline-internal.html) · [linked.html](Assignment_10/linked.html) |
| 11 | CSS units and custom properties | [Guide](Assignment_11/readme.md) | [units.html](Assignment_11/units.html) · [variables.html](Assignment_11/variables.html) |
| 12 | Box model and overflow | [Guide](Assignment_12/readme.md) | [box-model.html](Assignment_12/box-model.html) · [card.html](Assignment_12/card.html) · [scroll.html](Assignment_12/scroll.html) |
| 13 | Flexbox | [Guide](Assignment_13/readme.md) | [centred-cards.html](Assignment_13/centred-cards.html) · [nav-flex.html](Assignment_13/nav-flex.html) · [wrapping-cards.html](Assignment_13/wrapping-cards.html) |
| 14 | CSS Grid | [Guide](Assignment_14/readme.md) | [dashboard-areas.html](Assignment_14/dashboard-areas.html) · [gallery.html](Assignment_14/gallery.html) · [grid-first.html](Assignment_14/grid-first.html) |
| 15 | Mobile-first responsive layouts | [Guide](Assignment_15/readme.md) | [mobile-first.html](Assignment_15/mobile-first.html) · [responsive-image.html](Assignment_15/responsive-image.html) · [responsive-text.html](Assignment_15/responsive-text.html) |

## Study and review

To check the assignment index without opening any coursework files or contacting
external sites, run from the repository folder:

```sh
python scripts/check_index.py
python scripts/test_check_index.py
```

The standard-library checker verifies 15 ordered rows and the exact-case local
guide in the Instructions column and distinct HTML or terminal-output paths
in the Existing examples column. It checks the four-column layout and plain
local file targets; query strings, fragments and invisible controls are
rejected rather than silently ignored. Repeated links, including URL-encoded
aliases, cannot stand in for examples. Its fixture tests
do not modify or evaluate assignment answers.

Read the assignment guide, run the existing example, and change one small property locally to understand its effect. Check the result in a narrow and wide browser viewport. In browser developer
tools, the Network panel can reveal missing local CSS or images; the Console
can reveal errors. For the examples on tables and forms, try keyboard Tab
navigation and inspect the visible labels. Do not submit personal details into
training forms. Forms in these static examples are not production authentication or storage systems.

In Assignment 08, `signup.html` demonstrates a POST form referencing
`thanks.html`, which is not included. The static Python server does not process
POST requests. Review the field labels and types without submitting that form.
In `signup-required.html`, click Submit with the required fields still empty to
observe the browser's built-in validation without sending any data.

The original screenshots, source files and [historical overview](README.txt) remain in the repository. This index documents existing materials; it does not add new coursework solutions or claim completed assessments.
