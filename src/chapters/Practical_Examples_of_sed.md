## **Practical Examples of sed**

**1. Replacing Version Numbers:**

```bash
sed -i 's/version="1.2.3"/version="1.2.4"/g' file.txt
```

The slash separates the pattern, replacement, and flags. You can choose a different delimiter when it makes the expression easier to read. The `-i` option edits the file in place; GNU and BSD versions of `sed` differ in their handling of backup extensions, so check the syntax on your platform.

When writing output through a shell redirection, do not redirect directly back to the input file: the shell can truncate it before `sed` reads it. Write to a temporary file first, or use a suitable in-place option.

This replaces all occurrences of version="1.2.3" with version="1.2.4" in file.txt, editing the file in place.

- -i: Edits the file in place.

- s/old/new/g: s for substitution. old is the text to be replaced, new is the replacement text. g stands for "global", replacing all occurrences on a line.

**2. Using Different Delimiters:**

```bash
sed -i 's|old_path|/new/path|g' script.sh
```

This replaces old_path with /new/path in script.sh using \| as delimiters, useful if your replacement text contains /.

**3. Multiple Replacements on One Line:**

```bash
sed -i 's/old1/new1/g; s/old2/new2/g' file.txt
```

This makes two replacements in file.txt: old1 with new1 and old2 with new2.

**4. Using Variables:**

```bash
VERSION="2.0.0"
sed -i "s/version=\"1.2.3\"/version=\"${VERSION}\"/g" file.txt
```

This replaces the version number with the value of the VERSION variable, demonstrating dynamic substitution.

**5. Deleting Lines Containing a Pattern:**

```bash
sed -i '/# This line is a comment/d' config.txt
```

This removes any lines containing the comment \# This line is a comment in config.txt.

**6. Using Extended Regular Expressions (-E or -r):**

```bash
sed -E 's/^[0-9]+ (.*)/\1/' file.txt
```

This command uses extended regular expressions (-E) to remove leading numbers followed by a space from each line in file.txt.

**7. Replacing Text on a Specific Line:**

```bash
sed -i '13s/old_value/new_value/' source_code.c
```

This replaces old_value with new_value on line 13 of source_code.c.

**Key Points:**

- **Delimiters:** You can use any character as a delimiter for sed substitutions, as long as it doesn't appear in the old or new text.

- **Safety:** Like rm, sed -i modifies files in place. Always back up important files before using sed -i.

- **Regular Expressions:** sed is powerful because of its support for regular expressions. Explore regular expressions to perform more complex text manipulations.

This set of examples demonstrates the versatility of sed in handling various text editing tasks. As you explore further, you'll find that sed is an indispensable tool for automating text processing in shell scripts.


