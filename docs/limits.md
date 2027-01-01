# Limits

- **No switch between light and dark on the page.** The theme has no script. `COLOR_SCHEME` sets one look for all
  visitors.
- **E-mails** are those of allauth.
- **The pages of allauth's headless mode** are your own, so the theme has nothing to do there.
- **Logos of providers** come from [Simple Icons](https://simpleicons.org). Brands that do not allow it, such as
  Microsoft and LinkedIn, have their name only.
- **Forms with widgets of other packages**: text fields, selects, checkboxes and files have the look of Kumo. A
  widget with markup of its own needs its own stylesheet, for example in `STYLESHEETS`.
- **Not from Cloudflare.** This project is not affiliated with, endorsed by or supported by Cloudflare. "Cloudflare" and
  "Kumo" name the design that it follows and the library that it takes it from. It contains no logo of Cloudflare.

Some colours differ from Kumo, because text needs a contrast of 4.5 to be read easily:

- Grey and yellow text is a little darker in light mode.
- The line around an empty checkbox is a little darker.
- The gloss of filled buttons ends above their text, and the red of buttons is darker.
- Hints in empty fields are darker, and lighter in dark mode.

Tested are the engines of Chrome, Firefox and Safari in their current versions on Linux. The stylesheets use
`light-dark()`, `oklch()` and `color-mix()`, which browsers have since May 2024.
