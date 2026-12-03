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

I would be tempted to use Python if you are doing advanced string manipulation/JSON.

Common commands. Lots are for managing GitHub releases/tags/GitHub API and extracting release ids and such. jq -r very popular (raw output, that is, no quotes.) jq -c also popular (print on one line.) jq --arg should be used more frequently; variable injection manually is very weird as to what people are doing. Using -c with -r is redundant. You can also avoid piping jq to jq via jq '.icons \| keys \| .\[\]' manifest.json. Lots of unnecessary uses of cat and echo; jq can pass in a filename as its second argument.

Jq is a command-line JSON parser. It is very powerful and can even parse messy JSON. However, it has a few useful features to ensure output correctness and safety. As with all commands, it has some behaviors on failure which may or may not be desirable.

Knowing about the pitfalls and workarounds allow you to use jq more robustly and avoid changing it with other commands which can cause parsing issues later on that are difficult to debug.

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

### If the JSON isn't valid, jq will stop parsing and will print incomplete output

Be careful when parsing documents that could be invalid JSON because jq will print the first part that parsed correctly. If you're piping it, it may appear that it was parsed in its entirety. Always check status codes to ensure that the entire JSON block was parsed.

For example, I have a JSON document with one syntactically invalid entry but several entries before it are valid.

I run jq .\[\].friends test and get:

\...

\[

{

"id": 0,

"name": "Rosario Melendez"

},

{

"id": 1,

"name": "Melendez Brennan"

},

{

"id": 2,

"name": "Vincent Spence"

}

\]

parse error: Expected separator between values at line 448, column 7

I get output, but that output is incomplete. Ensure you check the status code from jq (in this case it was 4.) If I stored it in a variable, I would get a string but that string would be invalid because the parsing error didn't parse the entire file. If I just checked if the variable's length wasn't zero, then I wouldn't be getting the right output.

#### Just use set -e\...right? Right?

You may think that set -e will help. It can, if the output isn't piped. If it is piped, then the receiving program could line-buffer the input and start processing it when it could be invalid or incomplete.

It's easy to test this. Simply run:

#!/bin/bash

set -e

true \| jq invalid \| echo test

```bash
echo "I am still running"
```

The output is "test" followed by "I am still running" (although some errors), even though the command jq invalid failed (because the file doesn't exist.) The script still continued to run even though one of the lines returned a failure code. Also, the exit code from the script is 0, indicating success even though it was unsuccessful.

#### Considerations

Use jq's empty filter to validate the file before parsing, or check the error code after parsing the JSON.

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

Use jq -0 instead of -r to delimit using null characters.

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

Use -a when you need unicode safety.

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

**[After this, here are the next sections (not finished) it will continue with the weather app And introduce more complex things such as blue-green deployments as well as advanced deployment strategies including ARM and BICEP templates, infrastructure as code, security, and everything described below.]**
