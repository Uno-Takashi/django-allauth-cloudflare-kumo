# Research: Kumo theme for django-allauth

Read on 2026-12-31: django-allauth 65.23, Kumo 2.22.0.

## R1. How allauth can be themed

Its pages use `{% element %}` and `{% slot %}`, and extend `allauth/layouts/`. A tag such as `danger` or `outline` tells
an element what it is for. All pages keep to this, except for five with `{{ form }}`. Four of them have hidden fields
only. The fifth, `idp/oidc/authorization_form.html`, shows its fields without a style.

**Decision**: override all elements and layouts. The fifth page is extended, and its form is shown with the element `fields`.

**Alternative considered**: a copy of this page with one change. It would be the page of one release: the address of the form
changed in 65.19, and the template that it extends came with 65.13.

## R2. Size of the stylesheet

The stylesheet that comes with Kumo is about 300 kB and has classes of Tailwind, none for a component.

**Decision**: the build reads the classes, elements and attributes in the templates and drops all other rules, and then
the variables and animations that nothing reads any more.

**Alternative considered**: the complete file. Simpler, but every sign-in page would load components that it never has.

## R3. Dark mode without a script

Kumo writes its colours with `light-dark()` and sets `data-mode` on an element with a script.

**Decision**: the build writes each dark rule twice, for `[data-scheme="dark"]`, and for a dark system when the page has
no `data-scheme`. The server knows the option and writes the attribute.

## R4. Contrast

Kumo has grey text on its grey page with a contrast below 4.5.

**Decision**: change these colours in `theme.css` and say so in `docs/limits.md`.
