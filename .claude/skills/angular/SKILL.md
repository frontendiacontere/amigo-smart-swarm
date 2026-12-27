---
name: angular
description: How AmigoSmart writes Angular in apps/booking, apps/pro and libs/. Use when planning, writing or reviewing a component, route, form, service or front-end test.
---

# Angular in AmigoSmart

The reasons are in ADR-0001, BOOKING-0001 to 0003 and PRO-0001 to 0004. Checked against Angular 22.
If the installed version differs, its own types win over this page.

Colors, sizes and components come from `docs/ux/DESIGN.md`. Read its "Components" section before building a screen.

## Defaults

- Standalone components, signals, zoneless. `OnPush` is already the default: do not write it.
- `input()`, `output()`, `model()`, `inject()`. No decorators for inputs, no constructor injection.
- `@if`, `@for` with a real `track`, `@switch`. No `*ngIf`, no `NgModule`.
- `computed()` for anything that can be worked out. `effect()` only to reach something outside
  Angular, never to copy one signal into another.
- Types and constants shared by two files live in their own file.

## Where code goes

| Code | Place |
| --- | --- |
| Routing, layout, startup | the app |
| Screens and their state | the domain library |
| Sign-in, guards, interceptors, config | `libs/core` |
| Components that take inputs and never fetch | `libs/ui` |
| Request and response types | `libs/api-client`, generated: never edit it |

A domain library never imports another. If two need the same code, move it.

## State and requests

One service per domain library owns what the API owns. It exposes read-only signals and named
methods. Read with `httpResource` or the generated client; write with the client. Keep RxJS at that
edge. After a write, use the API's answer.

Show each state on purpose. `value()` throws while a resource is in error, so check first:

```ts
import { httpResource } from '@angular/common/http';
import { Component, input } from '@angular/core';

interface Service {
  id: string;
  name: string;
  minutes: number | null;
}

@Component({
  selector: 'as-service-list',
  template: `
    @if (services.error()) {
      <p role="alert">Could not load.</p>
      <button type="button" (click)="services.reload()">Retry</button>
    } @else if (services.hasValue()) {
      @for (service of services.value(); track service.id) {
        <p>{{ service.name }}: {{ service.minutes ?? 'unknown' }}</p>
      } @empty {
        <p>No services yet.</p>
      }
    } @else {
      <p aria-busy="true">Loading</p>
    }
  `,
})
export class ServiceList {
  readonly business = input.required<string>();
  protected readonly services = httpResource<Service[]>(
    () => `/api/public/businesses/${encodeURIComponent(this.business())}/services`,
  );
}
```

Real text comes from the translation file. An unknown value is never shown as `0`.

## Forms

Use signal forms (`@angular/forms/signals`), which are stable. Show an error after the field is
touched. Keep what was typed until the API confirms it.

```ts
import { Component, signal } from '@angular/core';
import { FormField, email, form, required, submit } from '@angular/forms/signals';

@Component({
  selector: 'as-contact-form',
  imports: [FormField],
  template: `
    <form (submit)="save($event)">
      <label for="email">Email</label>
      <input id="email" type="email" autocomplete="email" [formField]="contact.email" />
      @if (contact.email().touched() && contact.email().invalid()) {
        <p role="alert">Check the email.</p>
      }
      <button type="submit" [disabled]="contact().submitting()">Send</button>
    </form>
  `,
})
export class ContactForm {
  private readonly model = signal({ email: '' });
  protected readonly contact = form(this.model, (path) => {
    required(path.email);
    email(path.email);
  });

  protected save(event: Event): void {
    event.preventDefault();
    void submit(this.contact, async () => undefined);
  }
}
```

The action given to `submit` calls the API and returns its field errors, if any. Create the request's
key once per attempt to save, and reuse it on a retry (API-0004).

## Server rendering, booking app only

- Never touch `window`, `document` or storage while rendering. Use `afterNextRender`.
- Times and anything from a private link are never rendered on the server or cached.
- Return a real 404 for an unknown business, through `RESPONSE_INIT`.
- No personal data in a URL.

## Tests

Vitest. Test what a person sees or a caller depends on, through the page, by role and label. Fake the
HTTP call in its real response shape. Cover loading, empty, failed, unknown and a double press.
