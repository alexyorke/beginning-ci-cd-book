## Practical Examples for Additional Commands

### Environment variables

```bash
env
printf '%s\n' "$HOME"
```

`env` prints all environment variables, which can expose secrets in CI logs. Prefer printing only the non-sensitive value you need.

### Exit status

```bash
#!/bin/bash
if [ ! -d "/path/to/directory" ]; then
  echo "Directory not found!" >&2
  exit 1
fi
# ... rest of the script ...
exit 0
```

Zero normally indicates success; a nonzero exit status indicates failure.

### Chocolatey (Windows)

```powershell
choco install 7zip
choco install 7zip notepadplusplus
choco upgrade all -y
```

### Loops

```bash
while [ ! -f "my_file.txt" ]; do
  echo "Waiting for my_file.txt..."
  sleep 1
done
echo "File found!"
```

```bash
counter=0
while [ "$counter" -lt 10 ]; do
  echo "Counter: $counter"
  counter=$((counter + 1))
done
```

### Directory listing

```bash
dir
dir /path/to/directory
```

On Windows Command Prompt, `dir /a` also includes hidden entries. On Unix-like systems, use `ls -a`.

### Comparing files and directories

```bash
diff file1.txt file2.txt
diff --color file1.txt file2.txt
diff -r dir1 dir2
```

### apt package management

```bash
sudo apt update
sudo apt install vim
sudo apt upgrade
sudo apt remove vim
```

### Tips on working with JSON

`jq` reads, filters, and transforms JSON. Use `-r` for raw strings, `-c` for compact JSON, and `--arg` or `--argjson` to pass values into filters without manually constructing jq code. These options can be combined when their effects are useful. `jq` can read a filename directly; a separate `cat` is not required. For complex application logic, a general-purpose language may be easier to maintain.

### Use jq -r if you don't want quotes; don't use tr -d

Say you have a value in a JSON string that has quotes but you want to remove the quotes. You could do:

```bash
echo '{"x":"3"}' | jq .x | tr -d '"'
```

This returns `3`.

The issue is that you're assuming that the JSON will have no quoted values. For example, this returns the wrong value:

```bash
echo '{"x":"\"Three\""}' | jq .x | tr -d '"'
```

The result contains backslashes because `tr` removes the quotes from the JSON representation, rather than decoding the JSON string.

If you use -r:

```bash
echo '{"x":"\"Three\""}' | jq -r .x
```

The output is "Three" (with quotes) which probably was intended.

### Check parsing errors and pipeline status

`jq` can emit output for earlier JSON values before encountering an invalid later value. Check its exit status before relying on the results. A later command in a shell pipeline may succeed even when `jq` fails:

```bash
#!/bin/bash
set -e
printf 'not JSON' | jq . | cat
echo "The pipeline status came from cat"
```

In Bash, `set -o pipefail` makes the pipeline report a failure when a command in it fails. It does not prevent a downstream command from consuming partial output. For operations that must process only complete, valid results, write the output to a temporary file and act on it only after `jq` succeeds.

### Be careful with jq -r and newlines

Let's go back to an example file. You run cat test \| jq -c .\[\].friends and get the following output:

\[{"id":0,"name":"Cherie\\nFrederick"},{"id":1,"name":"Mcclure Howell"},{"id":2,"name":"Skinner Leon"}\]

\[{"id":0,"name":"Dana Stout"},{"id":1,"name":"Stacy Irwin"},{"id":2,"name":"Everett Paul"}\]

\[{"id":0,"name":"Billie Douglas"},{"id":1,"name":"Ebony Acosta"},{"id":2,"name":"Hunt Strickland"}\]

\[{"id":0,"name":"Mcclain Roberts"},{"id":1,"name":"Frankie Wynn"},{"id":2,"name":"Mckay Sanders"}\]

\[{"id":0,"name":"Rosario Melendez"},{"id":1,"name":"Melendez Brennan"},{"id":2,"name":"Vincent Spence"}\]

Each friend is on a line by themselves. This means I can loop over the lines and parse each JSON line individually, right? Well, in this example yes. If the names contain newlines, though, then you'll have broken JSON:

```bash
jq -r '.[].friends[].name' test
```

**Cherie**

**Frederick**

Mcclure Howell

Skinner Leon

Dana Stout

...

Here, Cherie and Frederick are on two seperate lines. If you were to parse them, then the names wouldn't match.

#### Considerations

With jq 1.7 or later, `--raw-output0` emits NUL-delimited strings for consumers that understand NUL delimiters; it fails if an output string itself contains a NUL. Alternatively, keep each value JSON-encoded with `jq -c` and parse it as JSON.

### Don't quote the output yourself, use -R

Wrapping the output in double quotes doesn't guarantee that the characters will be escaped correctly if the input contains double quotes.

### Use -a for escaping unicode characters

Depending on the JSON parser or other parsers in the pipeline, it might not expect non-ASCII chars.

If you are logging to a file and the logger doesn't expect UTF-8 output (and parses it as ASCII), then some characters could become corrupted.

For example,

```bash
echo "Á" | jq -R
```

This yields `"Á"`.

The -a switch changes this behavior and replaces them with escape sequences:

```bash
echo "Á" | jq -a -R
```

This yields `"\u00c1"`.

#### Considerations

Use `-a` when the receiving system requires ASCII-only JSON. UTF-8 is valid JSON and is normally preferable when supported.

### Use @filters instead of $() when concatenating strings

Running this command produces the right output,

```bash
echo '{"page":3}' | jq -r '"https://example.com/search?id=\(.page)"'
```

This outputs `https://example.com/search?id=3`.

But it gets dangerous if the number turns into text that contains non-URI safe characters:

If the value contains characters such as `[3-2]`, inserting it without URL encoding can cause `curl` to interpret the brackets as a range and report a bad-range error.

However, running:

```bash
echo '{"page":"[3-2]"}' | jq -r '@uri "https://example.com/search?id=\(.page)"'
```

This returns `https://example.com/search?id=%5B3-2%5D`; the interpolated value is URL encoded.

#### Considerations

Use jq's filters when concatenating inputs from multiple sources. Look into the \@sh filter for creating shell compatible output to ensure command interoperability.

These commands are using the GitHub API to perform a variety of tasks related to repository management, such as checking for tags, retrieving release information, obtaining commit details, and more. Below is an overview of their functionalities:

1\. **Checking if a Tag Exists**: Multiple commands are designed to check if a specific tag exists in a repository. This is commonly used in CI/CD pipelines to determine if a new release or deployment should be triggered.

2\. **Fetching Release Information**: Several commands retrieve information about the latest releases of different repositories, such as the latest release tag, release ID, asset IDs, etc. This is useful for automation scripts that deploy or update software based on the latest release.

3\. **Obtaining Commit Details**: Some commands fetch details about specific commits, like the commit date, the commit message, and the commit's SHA. This can be used for tracking changes or automating workflows based on commit history.

4\. **Pull Request and Issue Management**: A few commands involve extracting information about pull requests and issues (like PR numbers or issue labels). This is essential for automating workflows around issue tracking and PR management.

5\. **Extracting Repository Data**: Commands are used to extract various repository data, such as the number of stars, repository description, default branch, and contributor details. Such information is often used in metrics dashboards or repository documentation.

6\. **Download URLs for Assets**: Many commands are designed to extract download URLs for specific assets from releases. This is commonly used in scripts to automatically download the latest version of a software package or tool.

7\. **Workflow Management**: Some commands focus on retrieving information about GitHub Actions workflows, like workflow IDs, run conclusions, and statuses. This aids in managing and tracking CI/CD processes.

8\. **Setting Environment Variables**: Several commands set environment variables based on data fetched from the GitHub API, such as release tags, version numbers, or asset IDs. This is a common practice in CI/CD pipelines to pass dynamic data between steps.

Overall, these commands represent a diverse set of automated tasks related to software development and deployment, leveraging GitHub as a central platform for source code management and CI/CD processes.
