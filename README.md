# manglish-caption-tools

A small Python utility that cleans up social-media captions written in
Manglish (Malayalam in Latin letters), Malayalam script, or a mix of
both — the way captions are actually typed on a phone.

It fixes the messy bits without changing your words:

- Collapses repeated spaces and blank lines, trims each line
- Fixes spacing around punctuation (`super !!` → `super!!`,
  `varu.next` → `varu. next`)
- Moves hashtags to a tidy final line, removes duplicates
  (case-insensitive), and can cap how many are kept
- Unicode-normalises Malayalam text so it renders consistently

No dependencies — Python 3.10+ standard library only.

## Install

```bash
git clone https://github.com/adwinshju-netizen/manglish-caption-tools.git
cd manglish-caption-tools
```

Or just copy the `manglish_caption_tools/` folder into your project.

## Usage

As a library:

```python
from manglish_caption_tools import clean_caption

text = "#kerala innu   super day !! ellarum varu.next part varum #travel #Kerala"
print(clean_caption(text))
```

Output:

```text
innu super day!! ellarum varu. next part varum

#kerala #travel
```

Malayalam script works too:

```python
clean_caption("ഇന്ന്   നല്ല ദിവസം ! #കേരളം")
# "ഇന്ന് നല്ല ദിവസം!\n\n#കേരളം"
```

Options:

- `clean_caption(text, move_hashtags_to_end=False)` — keep hashtags
  where they are.
- `clean_caption(text, max_hashtags=5)` — keep at most 5 hashtags.

From the command line:

```bash
echo "#kerala innu super day !! #travel" | python -m manglish_caption_tools.cli
python -m manglish_caption_tools.cli caption.txt --max-hashtags 5
```

## Tests

```bash
python -m unittest discover -s tests
```

## Licence

MIT — see [LICENSE](LICENSE).
