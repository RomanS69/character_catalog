import pytest

from cli.arg_parser import ArgParser


def test_parse_selector_arguments_and_options() -> None:
    # Arrange
    parser = ArgParser()
    # Act
    args = parser.parse('fetch "Hu Tao" --sort name')
    # Assert
    assert args.selector == "fetch"
    assert args.arguments == ["Hu Tao"]
    assert args.options == {"--sort": "name"}


def test_parse_empty_input() -> None:
    # Arrange
    parser = ArgParser()
    # Act
    args = parser.parse("")
    # Assert
    assert args.selector == ""


def test_parse_bad_quotes_raises() -> None:
    # Arrange
    parser = ArgParser()
    # Act and assert
    with pytest.raises(ValueError):
        parser.parse('show "Hu')
