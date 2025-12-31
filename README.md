# Architectural Portfolio Web Application

#### Video Demo: [https://youtu.be/SK9xgEfF4p0](https://youtu.be/SK9xgEfF4p0)

---

## Description

This project is a full-stack web application built with **Flask**, **SQLite**, **Jinja**, and **Tailwind CSS**, designed as a personal architectural portfolio website. The application allows users to browse architectural projects, view detailed project pages, register and log in, and save projects to a personalized favorites list.

Rather than implementing a purely static site, this project emphasizes dynamic server-side rendering and persistent user interaction. Architectural project content is stored separately from user-generated data, reflecting a realistic and maintainable application structure. The project demonstrates core concepts taught in CS50, including routing, authentication, database design, and template-based rendering.

---

## Application Structure

### `app.py`

This is the main Flask application file and serves as the core controller of the project. It defines all routes, manages user sessions, handles authentication, and coordinates data flow between JSON content, the SQLite database, and Jinja templates.

Key responsibilities include:

* Routing for all pages, including project listings and detail views
* Loading project data from `projects.json`
* Managing login, registration, and logout using Flask sessions
* Handling favorite and unfavorite actions through POST requests
* Enforcing authentication with CS50’s `login_required` decorator

---

## Project Data (`projects.json`)

All architectural project content is stored in a single JSON file, `projects.json`. Each project follows a clearly defined schema:

* **`slug`**: A unique, human-readable identifier used for routing and database references
* **`title` / `subtitle` / `year`**: Core project metadata for presentation
* **`icon` / `cover` / `extra_images`**: Media assets used across different views
* **`question`**: A conceptual research or design question guiding the project
* **`description`**: A detailed narrative describing design intent and methodology

This JSON-based approach was chosen deliberately. Architectural projects are curated, relatively static, and narrative-driven, making them better suited to a flexible document-based format rather than a relational database. This design simplifies content editing while keeping project data independent from user-specific interactions.

Each project’s `slug` acts as a stable identifier across the application. It is used in URLs (`/project/<slug>`) and as a foreign reference in the favorites table, allowing clean integration between JSON content and relational user data.

---

## Database Design

User-related data is stored in a SQLite database (`users.db`). The database schema is intentionally minimal and focused on authentication and user interaction.

The **users** table stores registered accounts with securely hashed passwords. The **favorites** table implements a many-to-many relationship between users and projects by linking a `user_id` to a project’s `slug`. A UNIQUE constraint on `(user_id, project_slug)` prevents duplicate favorites at the database level, ensuring data integrity without relying solely on application logic.

A foreign key constraint enforces referential integrity between the favorites and users tables. Project data itself is not stored in the database; instead, the database references projects indirectly through their slugs, keeping the relational schema lightweight and purpose-driven.

---

## Templates and Rendering

The `templates/` directory contains all HTML templates rendered using Jinja:

* **`home.html`** – Landing page
* **`about.htnl`** - Displays a welcome message and provides a link to a PDF version of the portfolio
* **`projects.html`** – Displays all projects in a grid layout
* **`project.html`** – Shows detailed information for a single project
* **`favorites.html`** – Displays projects favorited by the logged-in user
* **`login.html` / `register.html`** – Handle authentication
* **`layout.html`** – Base template shared across all pages

Templates are designed to closely reflect the semantic roles of project data. For example, icons are used in listings, covers are emphasized on detail pages, and additional images are rendered conditionally only when available.

---

## User Interface and Interaction

All user interface state is derived from server-side data rather than client-side scripts. When rendering the project listing page, each project object is annotated at runtime with an `is_favorite` flag based on the currently authenticated user. This allows the interface to visually distinguish favorited and non-favorited projects using heart icons without modifying the underlying project data.

On individual project pages, the favorite status is recalculated per request and determines both the visual state of the heart icon and the form action. Favoriting and unfavoriting actions are implemented using POST requests, ensuring that state-changing operations are not triggered by simple URL visits or page refreshes.

This approach prioritizes clarity, correctness, and adherence to HTTP semantics while keeping frontend logic minimal and maintainable.

---

## Authentication and Authorization

Authentication follows CS50’s recommended practices:

* Passwords are securely hashed using Werkzeug
* Sessions are managed using Flask-Session
* Protected routes require authentication via `login_required`
* Errors are handled using CS50’s `apology` helper

Only authenticated users can favorite or unfavorite projects and access the favorites page.

---

## Design Decisions

Several intentional design decisions guided this project:

* **JSON for project content**: Projects are curated and narrative-based, making JSON a better fit than a relational database.
* **SQLite for user data**: User accounts and favorites require persistence, constraints, and relational integrity.
* **Minimal JavaScript**: All interactions are handled server-side to reduce complexity and improve reliability.
* **POST-only state changes**: Favoriting actions respect HTTP semantics.
* **Tailwind CSS**: Enables rapid, consistent styling with minimal custom CSS.

---

## Conclusion

This project demonstrates a complete, database-backed Flask application with authentication, user-specific interaction, and clear separation of concerns. By combining architectural content presentation with robust backend logic, the application reflects both technical growth from CS50 and a design-oriented mindset rooted in architectural thinking.
