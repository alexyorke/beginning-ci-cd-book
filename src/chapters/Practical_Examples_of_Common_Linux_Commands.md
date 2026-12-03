## **Practical Examples of Common Linux Commands**

Here are some practical examples demonstrating the usage of common Linux commands:

**1. find**

**Finding files with specific criteria:**

- Find all files in the current directory and its subdirectories named "config.txt":

```bash
find . -name "config.txt"
```

- Find all files in the current directory and its subdirectories modified in the last 24 hours:

```bash
find . -mtime -1
```

- Find all files in the current directory and its subdirectories with the "txt" extension:

```bash
find . -name "*.txt"
```

**Using find with -exec to execute commands:**

- Delete all files in the current directory and its subdirectories older than 30 days:

```bash
find . -type f -mtime +30 -exec rm -- {} \;
```

- Rename all files in the current directory and its subdirectories ending with ".bak" to ".txt":

```bash
find . -name '*.bak' -exec sh -c 'for f do mv -- "$f" "${f%.bak}.txt"; done' sh {} +
```

**Using find with null-delimited output:**

- Find all .txt files in the current directory and its subdirectories, then print their file sizes:

```bash
find . -name "*.txt" -print0 | xargs -0 du -h
```

**2. tar**

**Creating an archive:**

- Archive all files in the current directory into a file named "my_archive.tar":

```bash
tar -cf my_archive.tar *
```

- Archive all files in the "documents" directory into a file named "documents.tar", showing progress:

```bash
tar -cvf documents.tar documents/
```

- Create a compressed archive of all files in the "pictures" directory:

```bash
tar -czvf pictures.tar.gz pictures/
```

**Extracting an archive:**

- Extract the contents of "my_archive.tar" to the current directory:

```bash
tar -xf my_archive.tar
```

- Extract the contents of "documents.tar.gz" to the "extracted" directory:

```bash
tar -xzvf documents.tar.gz -C extracted
```

**Directory Structure of tar Archives:**

If you cd into a directory and then use tar -cf archive.tar \* to create an archive, the resulting archive will have a structure that reflects the relative paths of the files within the directory. For example, if your directory structure is:

directory/

- file1.txt

- subdirectory/

- file2.txt

The archive.tar will have a similar structure when extracted:

extracted/

- file1.txt

- subdirectory/

- file2.txt

**3. zip**

**Creating an archive:**

- Zip all files in the current directory into "my_archive.zip":

```bash
zip -r my_archive.zip *
```

- Zip the contents of the "documents" directory into "documents.zip":

```bash
zip -r documents.zip documents/
```

**Extracting an archive:**

- Extract the contents of "my_archive.zip" to the current directory:

```bash
unzip my_archive.zip
```

- Extract the contents of "documents.zip" to the "extracted" directory:

```bash
unzip -d extracted documents.zip
```

**4. for**

Print each name in the current directory:

```bash
for file in *; do
  echo "$file"
done
```

Create a backup of each `.txt` file:

```bash
for file in *.txt; do
  [ -f "$file" ] || continue
  cp -- "$file" "$file.bak"
done
```

Print the numbers 1 through 10, or repeat a command five times with a delay:

```bash
for i in {1..10}; do
  echo "$i"
done

for i in {1..5}; do
  echo "Executing command..."
  sleep 2
done
```

**5. touch**

Create an empty file if it does not exist, or update its timestamps if it does:

```bash
touch new_file.txt
touch important_file.txt
```

**6. Multiline strings and here-documents**

```bash
message="This is a multiline
string with variables: $HOME"
echo "$message"

cat <<EOF
This is another multiline
string.
EOF
```

**7. pwd**

`pwd` prints the current working directory.

**8. sleep**

```bash
sleep 5      # five seconds
sleep 10m    # ten minutes
sleep 2.5h   # two and a half hours (GNU sleep)
```

**9. apt-get**

```bash
sudo apt-get update
sudo apt-get -y install vim
sudo apt-get -y install vim curl git
```

**10. ln**

- Create a symbolic link named "my_link" pointing to the file "important_file.txt":

```bash
ln -s important_file.txt my_link
```

**11. df**

- Show free disk space for all mounted filesystems:It's useful if your runner is running out of space and you want to do some debugging, for example.

```bash
df -h
```

- Show free disk space for the "/home" filesystem:

```bash
df -h /home
```

**12. unzip**

- Unzip the contents of "my_archive.zip" to the current directory:

```bash
unzip my_archive.zip
```

- Unzip the contents of "documents.zip" to the "extracted" directory:

```bash
unzip -d extracted documents.zip
```

**13. grep**

- Find lines containing the word "error" in the file "log.txt":

```bash
grep "error" log.txt
```

- Find lines containing the pattern "error\[0-9\]+" (error followed by one or more digits) in the file "log.txt":

```bash
grep -E 'error[0-9]+' log.txt
```

- Find lines in all files in the current directory that contain the word "warning":

```bash
grep "warning" *
```
