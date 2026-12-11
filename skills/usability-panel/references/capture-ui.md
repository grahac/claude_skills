# Capture the UI

Goal: get the panel real screenshots of the changed experience. Never start a server, app, simulator, or other long-running process. Never use a production host. Only use what is already running.

First identify the project type from the repo: a web app (anything served over HTTP, any language or framework), a mobile app, a desktop app, or a CLI/library. Then follow the matching section.

## Web apps

### Find the URL

Use the first of these that responds.

**1. Explicit `url:`.** Use it as given.

**2. A local server for this checkout that's already running.**

1. **Expected port:** read it from the project's own config. That means dev scripts (`package.json` scripts, `Makefile`, `Procfile*`, `justfile`), framework config (whichever exists: `config/*`, `vite.config.*`, `next.config.*`, `settings.py`, `.env*` `PORT=`, and so on), and `docker-compose*.yml` port mappings. If nothing is configured, try the usual dev ports: 3000, 4000, 5000, 5173, 8000, 8080, 4321.
2. **Listening:** `lsof -nP -iTCP:<port> -sTCP:LISTEN`
3. **Belongs to this checkout.** Several projects and worktrees can be running at once.
   - Native process: `lsof -a -p <pid> -d cwd -Fn 2>/dev/null | sed -n 's/^n//p'` must equal (or be inside) `git rev-parse --show-toplevel`.
   - Docker (listener is `com.docker*` / `docker-proxy`): `docker ps --format '{{.Ports}} {{.Label "com.docker.compose.project.working_dir"}}'` must show the port mapped from a container whose working dir is this repo root.
   - A different checkout of the same repo isn't serving this branch. Don't use it.
4. **Responds:** `curl -s -o /dev/null -w '%{http_code}' http://localhost:<port>/`

If nothing matches on the expected port, list all listeners with `lsof -nP -iTCP -sTCP:LISTEN` and apply check 3 to each.

**3. PR preview deploy (PR targets only).** Look in `gh pr checks <n>` and `gh pr view <n> --json comments` for preview URLs (Vercel, Netlify, Render, Cloudflare Pages, Fly preview apps, and similar). Only use a URL that is clearly a preview: per-PR or branch subdomain, or a host containing `preview`, `pr-<n>`, or `staging`. Skip any host containing `prod`/`production`, and skip the product's main domain.

**None found:** tell the user what was checked (ports, checkouts, PR checks), then ask for a URL, for them to start the server, or for "skip".

### Map the change to routes

Use whatever route source the project has:
- **File-based routing** (Next.js, Nuxt, SvelteKit, Remix, Astro, and the like): the changed files under the routes or pages directory are the routes.
- **A route-listing command** the framework provides that only reads (examples: `bin/rails routes`, `php artisan route:list`, `mix phx.routes`): run it and match the changed handlers.
- **Otherwise:** find the router or URL config (`router.*`, `routes.*`, `urls.py`, and so on) and grep it for the changed controllers, views, handlers, or components. For a changed shared component, grep for where it's rendered to find the pages that use it.

For routes with params (`/projects/:id`), don't guess IDs. Open the parent list page and click through like a user would.

### Capture

Use whichever browser automation tool is available (Playwright MCP, agent-browser, or similar). Save full-page screenshots of each affected page to the run's `shots/` folder. When the flow is used on mobile, also capture it at 390px width.

### Login walls

If a page redirects to login, look for dev credentials in seed or fixture files, the README, or `.env.example`. If there are none, ask the user for test credentials or "skip". Never create accounts or write data to get past login.

## Mobile apps (native, React Native, Flutter)

Only use a simulator or emulator that's already running:
- iOS: `xcrun simctl list devices booted`. Screenshot with `xcrun simctl io booted screenshot <path>`.
- Android: `adb devices`. Screenshot with `adb exec-out screencap -p > <path>`.

These capture only the current screen. Ask the user to navigate to each affected screen, or to supply screenshots. If the project also has a web build that's already being served, treat it as a web app.

## Desktop apps and CLIs

- **Desktop:** ask the user for screenshots of the affected windows, or "skip".
- **CLI:** the experience is the text. Quote the changed help text, prompts, and output messages from the diff in the change brief. Only run commands that are read-only by design (`--help`, `--version`, `--dry-run`) to capture current output.

## Always

Screenshots the user supplies and images in the PR body are always included, whatever the project type.
