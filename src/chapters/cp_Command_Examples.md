## `cp` Command Examples

Copy a file to a new name. If the destination exists, `cp` normally overwrites it without prompting:

```bash
cp file.txt backup.txt
```

Copy a directory recursively into an existing destination directory:

```bash
cp -r project_folder/ destination_folder/
```

To copy the contents, including hidden entries, into an existing directory:

```bash
cp -r project_folder/. destination_folder/
```

To preserve attributes such as permissions and symbolic links when supported, use archive mode:

```bash
cp -a source_directory/ destination_directory/
```

Add `-v` for a list of copied files. GNU `cp` also supports `-T`, which treats the destination as a normal target rather than as a directory into which the source should be placed; it is not available on every platform. Archive mode preserves many attributes but does not remove extra files already present at the destination, so it does not by itself produce an exact mirror.

Check source and destination paths before copying, particularly when overwriting existing files.
