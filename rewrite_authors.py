def commit_callback(commit):
    # Change all authors and committers
    commit.author_name = b"adonis"
    commit.author_email = b"adonis7184@gmail.com"
    commit.committer_name = b"adonis"
    commit.committer_email = b"adonis7184@gmail.com"
    
    # Fix invalid UTF-8 in commit messages
    commit.message = commit.message.decode("utf-8", "replace").encode("utf-8")