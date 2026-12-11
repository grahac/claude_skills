# Capture the UI

Goal: get the panel real screenshots of the changed experience. Never start a server, app, simulator, or other long-running process. Never browse a production host (see the non-production check). Only use what is already running.

First identify the project type from the repo: a web app (anything served over HTTP, any language or framework), a mobile app, a desktop app, or a CLI/library. Then follow the matching section.

## Web apps

### Non-production check (every URL)

Run this on `url:`, on local and preview URLs, and on every page after a redirect.
- **Allowed:** `localhost`, `127.0.0.1`, `::1`, `*.local`, `*.test`, and any other host that passes the refusals below.
- **Refused:** any host with `prod` or `production` as a whole word or segment, and the product's production domains. Find those in deploy config (`CNAME`, `fly.toml`, `vercel.json`, `netlify.toml`, prod host settings such as `PHX_HOST` or `config/prod*`), in the README, and in landing-page links.

A refused URL is never browsed, including an explicit `url:`. Tell the user and ask for a non-production URL. If a page redirects to a refused host, stop capturing on that host and note it in the caveats.

### Find the URL

**Spec targets:** nothing is built yet, and screenshots of the current app would show the wrong experience. Skip capture unless the user supplies screenshots or mockups.

For branch and PR targets, use the first of these that passes the non-production check, serves the reviewed revision, and responds.

**1. Explicit `url:`.** The skill can't verify a remote revision. Record "revision unverified (user-supplied URL)" in the report.

**2. A local server that is serving the reviewed revision.**

1. **Expected port:** read it from the project's own config. That means dev scripts (`package.json` scripts, `Makefile`, `Procfile*`, `justfile`), framework config (whichever exists: `config/*`, `vite.config.*`, `next.config.*`, `settings.py`, `.env*` `PORT=`, and so on), and `docker-compose*.yml` port mappings. If nothing is configured, try the usual dev ports: 3000, 4000, 5000, 5173, 8000, 8080, 4321.
2. **Listening:** `lsof -nP -iTCP:<port> -sTCP:LISTEN`
3. **Find the server's checkout.**
   - Native process: its cwd is `lsof -a -p <pid> -d cwd -Fn 2>/dev/null | sed -n 's/^n//p'`.
   - Docker (listener is `com.docker*` / `docker-proxy`): `docker ps --format '{{.Ports}} {{.Label "com.docker.compose.project.working_dir"}}'`. Use the working dir of the container that publishes the port.
   - The server's checkout root is `git -C <dir> rev-parse --show-toplevel`. Skip the server if that fails.
4. **Serving the reviewed revision.** Several projects, worktrees, and branches can be running at once.
   - **Branch target:** the server's checkout root must equal this checkout's root.
   - **PR target:** in the server's checkout, `git rev-parse HEAD` must equal the PR head (`gh pr view <n> --json headRefOid`) and `git status --porcelain` must be empty. A server running from a checkout on `main`, or on an older commit of the branch, is serving the wrong build. Skip it.
5. **Responds:** `curl -s -o /dev/null -w '%{http_code}' http://localhost:<port>/`

If nothing matches on the expected port, list all listeners with `lsof -nP -iTCP -sTCP:LISTEN` and apply checks 3 and 4 to each.

**3. PR preview deploy (PR targets only).** Take preview URLs from `gh pr checks <n>`, which reports on the head commit. A URL found only in PR comments may be from an older build. Use it only if the comment names the head SHA.

**None found:** tell the user what was checked (ports, checkouts and their revisions, PR checks), then ask for a URL, for them to start the server on the reviewed revision, or for "skip".

Record in the report which source was used and whether the revision was verified.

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
