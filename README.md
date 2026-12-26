# Simple Text Stats

A small Python command-line utility that counts lines, words, and characters in a UTF-8 text file or standard input. It uses only the Python standard library.

## Requirements

Python 3.9 or later. No packages to install.

## Usage

```console
python text_stats.py example.txt
```

For the sample file `example.txt` containing `Hello world!` followed by a newline:

```text
lines: 1
words: 2
characters: 13
```

You can also pipe text into the program:

```console
echo Hello world! | python text_stats.py
```

Characters include spaces and line breaks. Text files use Python's standard newline normalization. Words are separated by whitespace, and a final line without a newline counts as a line. Empty text produces zero for all counts.

## Development

Run the tests with:

```console
python -m unittest -v
```

This is a new starter project maintained by [Shashank K S](https://github.com/Knightsurfers). Bug reports and small improvements are welcome through GitHub issues and pull requests.

## License

MIT. See [LICENSE](LICENSE).
