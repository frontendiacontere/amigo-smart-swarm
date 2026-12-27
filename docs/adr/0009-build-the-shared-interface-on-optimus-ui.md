# 0009. Build the shared interface on Optimus UI

Status: Accepted
Date: 2026-12-26

## Context

Both apps need buttons, fields, dialogs and lists that work by touch and keyboard, in two languages, and
look like [DESIGN.md](../ux/DESIGN.md). We considered:

- **Our own components on native elements.** The simplest and lightest. Dialogs, selects and date pickers
  are slow to get right for keyboards and screen readers.
- **Angular Material.** MIT, from the Angular team. Its look is Material Design, far from ours.
- **PrimeNG 22.** Mature, but no longer MIT.
- **Optimus UI.** MIT, a community continuation of PrimeNG 21, with 80+ components themed by tokens. Young,
  run by volunteers, and heavier than native elements.

The project owner chose Optimus UI.

## Decision

1. **Only `libs/ui` imports `@openng/*`.** Nx's `bannedExternalImports` refuses it in every other front-end
   project. An app gets the library's setup from `provideUi()`, exported by `libs/ui`.
2. `libs/ui` exports our own components and directives, prefixed `as`, with only the inputs a screen needs.
   It never re-exports a library component or type. Where it can, a wrapper is a directive on the native
   element, so labels, `autocomplete` and signal forms keep working. A wrapper is added when a screen
   needs it, with its test.
3. **The theme is our own preset, in `libs/ui/src/lib/theme/`.** One file holds the values of DESIGN.md, and
   the preset maps them to the library's tokens. Until the look-and-feel work, it uses Aura's values
   unchanged. Dark mode is off. Screens use our variables, `--as-*`, never the library's.
4. Forbidden everywhere: a selector on a library class (`.p-*`), `::ng-deep`, `!important` against the
   library, its `dt` and `pt` inputs for looks, and changing the theme while running. If tokens cannot
   express a design, we build that component ourselves.
5. **Weight.** An app's preset holds only the components that app uses, never a whole built-in preset. In
   `booking`, a component used after the first step loads with that step. A budget fails the build at 10%
   over the last measured size and warns at 5%. Raising one is its own commit, with the size before and
   after, raw and gzipped, and the component that caused it.
   All of `booking`'s JavaScript never passes 500 kB raw without the project owner's yes.
6. **Every style element carries the response's nonce.** `provideUi()` passes Angular's `CSP_NONCE` to the
   library. Each response gets a new nonce in its header and its HTML, including a page rendered earlier
   and cached. No shared cache stores the HTML. `apps/pro` is not served as plain static files: its
   container writes the nonce into `index.html`. That server is built with the container-service ADR, not
   before. There is no `'unsafe-inline'`.
7. **A component is allowed only if it works under the policy in SECURITY.md**, Trusted Types included. A
   browser test loads each wrapper with the real header and fails on any violation. The library's file
   upload is out, because `ui` never fetches. Text typed by a person never goes into an input that the
   library renders as HTML, such as a menu label.
8. **Text.** Every word a component shows or announces comes from our translation files, in Spanish and
   English, and changes with the language. The library's English defaults never reach a user.
9. **Accessibility is ours to prove.** The wrapper's author tests name, role, state, keyboard and focus.
   `qa-engineer` checks WCAG 2.2 AA in the running app, in both languages, at 320px and at 200% text. A
   wrapper that fails is not used.
10. **Versions.** Every `@openng` package has the same exact version. An update is its own pull request,
    with the release notes read and the wrapper tests, budgets and browser tests passing. We never patch
    the package in `node_modules`.
11. **Icons are our own SVGs in `libs/ui`**, as DESIGN.md draws them. `@openng/icons` is not installed.
12. `@angular/cdk` is installed at an exact version, because the library requires it. Our code does not
    import it. `chart.js` is not installed: it is optional, and nothing we plan draws a chart.

## Consequences

- We write and test a wrapper for each component. In return, replacing the library changes `libs/ui`, not
  the screens.
- **The booking page gets heavier.** In a trial with one button, one input and all of Aura, its JavaScript
  went from 274 to 532 kB (87 to 143 kB gzipped). Each response also carried 60 kB of styles, about 8 kB
  gzipped, which the browser cannot cache apart from the page. Rule 5 should save about 100 kB raw.
- **Some components fail Trusted Types.** They write raw HTML in some modes: table, dialog, toast, date
  picker, tooltip, carousel, galleria, pick list and order list, among others. An open issue covers it.
- The library aims at WCAG 2.1 AA, not 2.2, and has open accessibility issues.
- **Upgrades wait for volunteers.** Each major supports one Angular major, so we cannot move to Angular 23
  before Optimus does. There is no paid support.
- If `apps/pro` ever had to be static files, its styles would need `'unsafe-inline'`, through its own ADR.
  Scripts would stay strict.
- **Look again** if there is no release for six months, no version for a new Angular major three months
  after it ships, or a serious vulnerability without a fix for 30 days. We then stay on the last good
  version while we replace wrappers one by one, native elements first. We do not maintain a fork.

Checked on 2026-12-26: [package 2.2.3](https://registry.npmjs.org/@openng%2foptimus-ui),
[releases](https://github.com/openng-org/optimus-ui/releases),
[its commitments and limits](https://optimus.openng.org/philosophy),
[Angular versions](https://optimus.openng.org/installation),
[theming](https://optimus.openng.org/theming/styled),
[nonce setting](https://optimus.openng.org/configuration),
[accessibility target](https://optimus.openng.org/accessibility),
[Trusted Types issue](https://github.com/openng-org/optimus-ui/issues/327),
[Angular's nonce](https://angular.dev/best-practices/security),
[PrimeNG's license](https://registry.npmjs.org/primeng/latest),
[Angular Material](https://registry.npmjs.org/@angular%2fmaterial/latest).
Not checked: the nonce in a running browser, any component against WCAG, and Angular Material's weight.
