# django-fancybox

> [!WARNING]
> **This project is no longer maintained.** Fancybox 3 is archived by its
> authors. Please note that the bundled Fancybox 3.5.7 is licensed under
> GPLv3, or a commercial license for commercial use. For new projects use
> [django-venobox](https://github.com/bashu/django-venobox): VenoBox is MIT
> licensed and doesn't need jQuery.

[![PyPI version](https://badge.fury.io/py/django-fancybox.svg)](https://badge.fury.io/py/django-fancybox)
[![Python versions](https://img.shields.io/pypi/pyversions/django-fancybox.svg)](https://pypi.python.org/pypi/django-fancybox/)
[![Django versions](https://img.shields.io/pypi/djversions/django-fancybox.svg)](https://pypi.python.org/pypi/django-fancybox/)
[![Tests](https://github.com/bashu/django-fancybox/actions/workflows/test.yml/badge.svg)](https://github.com/bashu/django-fancybox/actions/workflows/test.yml)

This is a [Django](https://www.djangoproject.com/) integration of [Fancybox](http://fancyapps.com/fancybox/).

## Installation

First install the module, preferably in a virtual environment. It can be installed from PyPI:

```shell
pip install django-fancybox
```

### External dependencies

* jQuery - This is not included in the package since it is expected that in most scenarios this would already be available.

## Setup

Add `fancybox` to `INSTALLED_APPS`:

```python
INSTALLED_APPS += ("fancybox",)
```

Be sure you have the `django.template.context_processors.request` processor

```python
TEMPLATES = [
    {
        ...
        "OPTIONS": {
            "context_processors": [
                ...
                "django.template.context_processors.request",
            ],
        },
    },
]
```

and just include `fancybox` templates

```html+django
{% include "fancybox/fancybox_css.html" %} {# Before the closing head tag #}
{% include "fancybox/fancybox_js.html" %} {# Before the closing body tag #}
```

When deploying on production server, don't forget to run:

```shell
python manage.py collectstatic
```

## Usage

Extend base template for ajax requests

```html+django
{% extends request.headers.x_requested_with|yesno:"fancybox/base.html,base.html" %}
```

Add `class="fancybox"` to a link, and set the href to a page you want to display

```html+django
<a data-fancybox data-type="ajax" href="{% url 'remote.html' %}" class="fancybox">Click here</a>
```

Please see `example` application. This application is used to manually test the functionalities of this package. This also serves as a good example.

## License

`django-fancybox` is released under the BSD license.

The bundled Fancybox 3.5.7 (`fancybox/static/fancybox/`) is not covered by it: Fancybox is licensed under GPLv3 for open source use, see [LICENSE](https://github.com/bashu/django-fancybox/blob/develop/src/fancybox/static/fancybox/LICENSE), or under a commercial license for commercial use.
