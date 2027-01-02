# django-allauth-cloudflare-kumo

[![CI](https://github.com/Uno-Takashi/django-allauth-cloudflare-kumo/actions/workflows/ci.yml/badge.svg)](https://github.com/Uno-Takashi/django-allauth-cloudflare-kumo/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fdjango-allauth-cloudflare-kumo.u-not.app%2Fcoverage%2Fbadge.json)](https://django-allauth-cloudflare-kumo.u-not.app/coverage/)
[![PyPI](https://img.shields.io/pypi/v/django-allauth-cloudflare-kumo)](https://pypi.org/project/django-allauth-cloudflare-kumo/)

The pages of [django-allauth](https://allauth.org) in the design of [Kumo](https://kumo-ui.com): sign in, sign up, e-mail
addresses, two-factor authentication, social accounts, sessions and the consent pages of the identity provider.

![The sign-in page, and the two-factor page in dark mode](docs/images/overview.png)

- **One line to install.** The theme overrides the elements and layouts of allauth, so all pages have the look, and
  your own templates still win.
- **No JavaScript and no inline styles.** It works with a strict Content Security Policy.
- **Light and dark**, following the system of the visitor or fixed.
- **Tested** on all pages in Chromium, Firefox and WebKit: contrast, labels, phones, and nothing of allauth lost.

[Look at all pages in the preview](https://django-allauth-cloudflare-kumo.u-not.app/).

## Installation

Python 3.10 or later, Django 5.2 or later, django-allauth 65.8.1 or later.

```bash
pip install django-allauth-cloudflare-kumo
```

Put the theme **before** `allauth`:

```python
INSTALLED_APPS = [
    "allauth_cloudflare_kumo",
    # ...
    "allauth",
    "allauth.account",
]
```

That is all. A few things are options:

```python
ALLAUTH_CLOUDFLARE_KUMO = {
    "SITE_NAME": "Bookshop",
    "COLOR_SCHEME": "dark",
}
```

## Documentation

- [Installation](docs/installation.md): requirements, own templates, Content Security Policy
- [Options](docs/options.md): name, logo, colours
- [How it works](docs/how-it-works.md): the elements of allauth and the stylesheets
- [Limits](docs/limits.md): what the theme does not do
- [Development](docs/development.md): tests, architecture, releases
- [Changelog](CHANGELOG.md)

## Licence

MIT. Parts of Kumo, Tailwind CSS and Phosphor Icons and the logos of Simple Icons are included; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This project is not affiliated with, endorsed by or supported by Cloudflare or the django-allauth project. "Cloudflare" and
"Kumo" name the design that it follows and the library that it takes it from. It contains no logo of Cloudflare.
