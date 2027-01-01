from unittest.mock import patch

from tests.utils import assert_response

from fbv.views import html_view


def test_template_name_and_context(rf):
    response = html_view(rf.get("/"), template_name="test/template.html", context={"test": 123})

    assert_response(response, content="asdf 123")


def test_template_name_and_empty_context(rf):
    response = html_view(rf.get("/"), template_name="test/template.html", context={})

    assert_response(response, content="asdf ")


def test_template_name(rf):
    response = html_view(rf.get("/"), template_name="test/template.html")

    assert_response(response, content="asdf ")


def test_template_name_without_extension(rf):
    response = html_view(rf.get("/"), template_name="test/template")

    assert_response(response, content="asdf ")


def test_template_name_in_context(rf):
    response = html_view(rf.get("/"), context={"TEMPLATE": "test/template.html", "test": 123})

    assert_response(response, content="asdf 123")


@patch("django.template.loader.get_template")
def test_no_template_name(get_template, rf):
    html_view(rf.get("/"))

    get_template.assert_called_once_with("fbv/html_view.html", using=None)
