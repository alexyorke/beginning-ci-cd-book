## **Practical Examples for mkdir and curl**

**mkdir**

- **Creating a single directory:**

```bash
mkdir new_directory
```

- **Creating multiple directories at once:**

```bash
mkdir -p path/to/nested/directory
```

This creates all the parent directories if they don't exist.

- **Creating multiple directories in the current directory:**

```bash
mkdir dir1 dir2 dir3
```

**curl**

**Basic Usage:**

- **Downloading a web page:**

```bash
curl https://www.example.com
```

- **Downloading a file:**

```bash
curl -o file.txt https://www.example.com/file.txt
```

- **Downloading a file using the filename from the URL:**

```bash
curl -O https://www.example.com/file.txt
```

- **Following redirects:**

```bash
curl -L https://www.example.com/redirect
```

**Sending Headers:**

- **Sending an Authorization header:**

```bash
curl -H "Authorization: Bearer your_token" https://api.example.com
```

**Making POST Requests:**

- **Sending a POST request with data:**

```bash
curl -X POST -d "name=John&email=john.doe@example.com" https://api.example.com/users
```

- **Sending a POST request with a file:**

```bash
curl -X POST -F "file=@file.txt" https://api.example.com/upload
```

**Using Variables:**

- **Storing a URL in a variable:**

```bash
url="https://www.example.com"
curl "$url"
```

- **Escaping special characters:**

```bash
url="https://www.example.com/search?query=hello%20world"
curl "$url"
```

**Error Handling:**

- **Failing on HTTP client and server errors:**

```bash
curl -f https://www.example.com/nonexistent_page
```

- **Outputting status codes with -w:**

```bash
curl -w "%{http_code}" https://www.example.com
```

**Retry Flags:**

- **Retrying failed requests:**

```bash
curl --retry 3 --connect-timeout 10 https://www.example.com
```

**Piping Output:**

- **Downloading a script and executing it:**

```bash
curl -o script.sh https://www.example.com/script.sh
bash script.sh
```

**Handling Multi-File Transfers:**

- **Stopping the process on the first failure:**

```bash
curl --fail-early -o file1.txt https://www.example.com/file1.txt -o file2.txt https://www.example.com/file2.txt
```


**Remember:**

- `-o` is generally preferred over redirection operators (`>`) for writing to files, as it allows for retry flags.
- Use `-w` to cleanly output status codes instead of parsing command-line output.
- Be aware of status codes in multi-file transfers.

These examples illustrate the versatility of `mkdir` and `curl` for managing directories and interacting with web resources. Experiment with different options and combinations to tailor them to your specific needs.

By default, curl can return success after receiving an HTTP error response because the transfer itself succeeded. Use `-f` to return a nonzero status for HTTP responses of 400 or higher, with documented exceptions; it does not reject every non-200 response. If the URL ends in `/`, use `-o` and specify a local filename rather than relying on `-O`.

In scripts, `curl -fsSL URL` combines:

- `-f`: fail for HTTP client and server errors instead of writing the error response body.
- `-s`: suppress the progress meter and error messages; successful response data is still written.
- `-S`: show error messages even with `-s`.
- `-L`: follow redirects.

For downloads, `-O -J` can use a filename supplied in the server's `Content-Disposition` header. Because the server controls that name, it may differ across responses or be unsuitable for an automated job. Prefer `-o` with an explicit, trusted destination when a predictable filename matters. Treat downloaded scripts as untrusted until you verify their source and integrity; do not execute them solely because a download succeeded.
