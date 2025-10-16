#!/bin/bash

# Arg check if they did not read the docs :'(
if [ "$#" -ne 4 ]; then
    echo "Usage: $0 <SFTP_IP> <SFTP_USER> <DEST_PATH> <SOURCE_FOLDER>"
    exit 1
fi

# Variables from args
SFTP_IP="$1"
SFTP_USER="$2"
DEST_PATH="$3"
SOURCE_FOLDER="$4"

# Create dest folder on sftp endpoint
init_folder() {
  local dest_path="$1"

  ssh "$SFTP_USER@$SFTP_IP" <<EOF
    if [ -d "$dest_path" ]; then
        echo "App folder already exists. Will only upload 'newer' files."
    else
        echo "Creating app folder."
    fi
    mkdir -p "$dest_path"
    echo "Created app folder."
EOF
}

# Is installed on Amiga by default; only check locally.
install_rsync() {
  if dpkg -s rsync &>/dev/null; then
    echo 'rsync is installed'
  else
    echo 'rsync not installed. Will install.'
    sudo apt-get install rsync
  fi
}

upload_using_rsync() {
    echo 'Attempting upload to server using rsync.'
    local source_folder="$1"
    local dest_path="$2"

    rsync -avz --update --exclude 'venv' --exclude '.venv' "$source_folder/" "$SFTP_USER@$SFTP_IP:$dest_path"
}

# Function to execute install.sh on the SFTP server
execute_install_script() {
    echo 'Attempting install.sh execution.'
    local dest_path="$1"

    ssh "$SFTP_USER@$SFTP_IP" <<EOF
    cd "$dest_path" || { echo "Directory not found: $dest_path"; exit 1; }
    bash install.sh
EOF
}

execute_entry_script() {
    echo 'Attempting entry.sh execution.'
    local dest_path="$1"

    ssh "$SFTP_USER@$SFTP_IP" <<EOF
    cd "$dest_path" || { echo "Directory not found: $dest_path"; exit 1; }
    bash entry.sh
EOF
}

install_rsync
init_folder "$DEST_PATH"
upload_using_rsync "$SOURCE_FOLDER" "$DEST_PATH"

# If you want to force execute with a broken manifest you can uncomment the execute_entry_script and comment out the execute_install_script.

#execute_install_script "$DEST_PATH"
execute_entry_script "$DEST_PATH"