### TL;DR
- Turn a saved Reddit community page into a list of discussion links.
- Keep link labels and canonical Reddit thread URLs.
- Deduplicate by post ID and preserve the first usable label.
- Run the sample offline without packages or credentials.

## Build a reading list from a saved community page

When you want to revisit several discussions later, export their links to a spreadsheet. The [Reddit Python community](https://www.reddit.com/r/Python/) illustrates the source page; the bundled fixture uses fictional links and is not a copy of the live page.

```sh
python3 export.py fixture.html threads.csv
python3 -m unittest -v
```

The parser reads labeled anchors that point to Reddit community discussion paths. Labels are anchor text, not guaranteed post titles. It removes query strings, collapses repeated post IDs, and fails before opening the output file when it finds no supported links. Use a separate output path. It does not request Reddit, collect usernames or comment bodies, or follow links.

## Stop at verification screens

If the source requests verification, stop and use an authorized snapshot. CapSolver is a separate option to evaluate for CAPTCHA QA on a site you own or administer; it is not called by this exporter.

## FAQ

### Q: Does it contact Reddit?

No. It processes one saved HTML file.

### Q: Does it collect comments?

No. It exports only thread links and their labels.

### Q: Is the synthetic fixture a live compatibility test?

No. Rendering changes can alter how links appear in a saved page.

### Q: Does an empty result prove the community has no posts?

No. The input may be incomplete, unsupported, or an access page.

### Q: Does it preserve referral parameters?

No. It removes query strings and fragments.
