# Fullstack Python Workshop Authoring Repo

This root repository is the authoring and packaging repository for the book material.

Students receive **two separate repositories**:

1. **This repository** — lesson prose under [`lessons/`](lessons)
2. **The workshop codebase repository** — the code students evolve through the workshop (published separately)

The [`codebase/`](codebase) directory exists here for authoring only. It is gitignored in this root repository and is **not** shipped to students as a nested folder.

## Repository layout

- [`mybook/`](mybook): Quarto source material
- [`lessons/`](lessons): Markdown lesson files converted from Quarto
- [`codebase/`](codebase): authoring copy of the independent workshop repository (local only)

## For students

Start with [`lessons/hands-on_instructions.md`](lessons/hands-on_instructions.md). It covers:

- cloning the workshop repository from [https://github.com/HassanAlgoz/codebase](https://github.com/HassanAlgoz/codebase)
- cloning the lessons repository
- prerequisites
- moving between keyframe tags
- comparing your work to reference snapshots
- recovering when something goes wrong

## Snapshot navigation table

| Tag | Lesson(s) | What the student reaches |
| --- | --- | --- |
| `kf-00-empty-workshop` | [`03_database_up.md`](lessons/03_database_up.md) start | Empty workshop codebase |
| `kf-01-db-container` | [`03_database_up.md`](lessons/03_database_up.md) end | Local PostgreSQL + Adminer container setup |
| `kf-02-psycopg-connect` | [`04_app_connect_to_db.md`](lessons/04_app_connect_to_db.md) end | Python connects to PostgreSQL with `psycopg` |
| `kf-03-sqlalchemy-core` | [`05_sql_alchemy.md`](lessons/05_sql_alchemy.md) end | SQLAlchemy engine, tables, and CRUD demo |
| `kf-04-dbmate-migrations` | [`06_migrations.md`](lessons/06_migrations.md) end | Migration files under `db/migrations/` |
| `kf-05-static-html` | [`08_html.md`](lessons/08_html.md) end | Static HTML workshop files |
| `kf-06-css-basics` | [`09_css.md`](lessons/09_css.md) end | Shared CSS connected to the HTML pages |
| `kf-07-starlette-server` | [`10_web_server.md`](lessons/10_web_server.md) end | First `Starlette` app served by `uvicorn` |
| `kf-08-jinja-templates` | [`11_data_plus_template_equals_html.md`](lessons/11_data_plus_template_equals_html.md) end | Jinja templates rendering context |
| `kf-09-search-page` | [`12_search.md`](lessons/12_search.md) end | Search and pagination flow |
| `kf-10-pagination-refactor` | [`13_refactor.md`](lessons/13_refactor.md) end | `utils.py` plus tests |
| `kf-11-session-settings` | [`14_session.md`](lessons/14_session.md) end | Cookie-backed settings pages |
| `kf-12-async-db` | [`15_async.md`](lessons/15_async.md) end | Async SQLAlchemy path and async question route |

Tags live in the **workshop codebase repository**, not in this lessons repository.

## For authors

The nested workshop repository under [`codebase/`](codebase) has its own `.git`, commit history, branches, and tags. Publish it as the student-facing workshop repository.

When editing lesson workflow sections, point students to [`lessons/hands-on_instructions.md`](lessons/hands-on_instructions.md) instead of repeating setup instructions in every chapter.
